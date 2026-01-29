import yfinance as yf
import pandas as pd


def download_market_data(tickers: list, start_date: str) -> pd.DataFrame:
    """
    Descarga datos ajustados de cierre desde Yahoo Finance.
    """
    print(f"Descargando datos para: {tickers} desde {start_date}...")
    try:
        data = yf.download(tickers, start=start_date)['Close']

        # Validación: Si descargamos 1 solo activo, yfinance devuelve una Serie, no un DataFrame.
        # Esto lo convierte a DataFrame siempre para evitar bugs.
        if isinstance(data, pd.Series):
            data = data.to_frame()

        if data.empty:
            raise ValueError("No se descargaron datos. Verifica los tickers o tu internet.")

        return data.dropna()
    except Exception as e:
        print(f"Error crítico descargando datos: {e}")
        return pd.DataFrame()


def normalize_to_base_100(df: pd.DataFrame) -> pd.DataFrame:
    """Rebasa los precios a 100."""
    return (df / df.iloc[0]) * 100


def calculate_spread(df: pd.DataFrame, target_col: str, benchmark_col: str) -> pd.DataFrame:
    """Calcula el Alpha (Diferencial)."""
    df['Spread'] = df[target_col] - df[benchmark_col]
    return df