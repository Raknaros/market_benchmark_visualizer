import numpy as np
import pandas as pd


def calculate_financial_metrics(df_prices: pd.DataFrame, benchmark_col: str = '^GSPC') -> pd.DataFrame:
    """
    Calcula métricas clave: Rendimiento Total, Volatilidad, Sharpe y Beta.
    Asume que los precios son 'Adj Close' (Total Return).
    """
    # 1. Calcular Retornos Diarios (Porcentuales)
    # pct_change() calcula: (Precio_t / Precio_t-1) - 1
    returns = df_prices.pct_change().dropna()

    metrics = []
    market_returns = returns[benchmark_col]

    # Tasa libre de riesgo asusmida (ej. 4% anual) para el Sharpe Ratio
    risk_free_rate = 0.04

    for col in df_prices.columns:
        # A. Rendimiento Total Acumulado (CAGR simplificado o Retorno Total Simple)
        total_return = (df_prices[col].iloc[-1] / df_prices[col].iloc[0]) - 1

        # B. Volatilidad Anualizada (Desviación Estándar * Raíz de 252 días de trading)
        volatility = returns[col].std() * np.sqrt(252)

        # C. Sharpe Ratio (Retorno Excedente / Volatilidad)
        # (Mean Daily Return * 252 - Rf) / Volatility
        annualized_return = returns[col].mean() * 252
        sharpe = (annualized_return - risk_free_rate) / volatility

        # D. Beta (Sensibilidad al mercado)
        # Covarianza(Activo, Mercado) / Varianza(Mercado)
        covariance = returns[col].cov(market_returns)
        market_variance = market_returns.var()
        beta = covariance / market_variance

        # E. Max Drawdown (La peor caída desde un pico histórico en el periodo)
        # Calculamos el pico acumulado hasta la fecha
        rolling_max = df_prices[col].cummax()
        daily_drawdown = df_prices[col] / rolling_max - 1.0
        max_drawdown = daily_drawdown.min()

        metrics.append({
            'Ticker': col,
            'Total Return': total_return,
            'Volatility (Ann.)': volatility,
            'Sharpe Ratio': sharpe,
            'Beta': beta,
            'Max Drawdown': max_drawdown
        })

    return pd.DataFrame(metrics).set_index('Ticker').sort_values(by='Sharpe Ratio', ascending=False)