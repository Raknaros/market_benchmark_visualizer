from src.data_loader import download_market_data, normalize_to_base_100
from src.insights import generate_market_report
from src.plotter import plot_performance_comparison
from src.metrics import calculate_financial_metrics
import pandas as pd


def run():
    # 1. Configuración: Ahora usamos una LISTA de activos
    # Agrega los que quieras comparar
    ASSETS = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
    BENCHMARK = '^GSPC'

    # Unimos todo en una sola lista para la descarga
    TICKERS = ASSETS + [BENCHMARK]
    START_DATE = '2021-01-01'

    print("--- INICIANDO QUANT ANALYZER ---")

    # 2. Pipeline de Datos
    raw_data = download_market_data(TICKERS, START_DATE)

    if not raw_data.empty:
        # A. Normalización y Gráfico
        normalized_data = normalize_to_base_100(raw_data)
        plot_performance_comparison(normalized_data, BENCHMARK)

        # B. Reporte Financiero
        print("\n--- TABLA DE MÉTRICAS ---")
        metrics_df = calculate_financial_metrics(raw_data, benchmark_col=BENCHMARK)
        pd.options.display.float_format = '{:,.2%}'.format
        print(metrics_df)

        # C. EL TOQUE FINAL: Análisis Escrito
        generate_market_report(metrics_df, BENCHMARK)

        # Formateo bonito para imprimir
        pd.options.display.float_format = '{:,.2%}'.format
        # El Sharpe y Beta no son porcentajes, los corregimos visualmente si es necesario,
        # pero para simplicidad ahora imprimimos todo formateado.
        print(metrics_df)

        print("\nINTERPRETACIÓN RÁPIDA:")
        best_sharpe = metrics_df.index[0]
        print(f"* El activo con mejor retorno ajustado al riesgo es: {best_sharpe}")

    else:
        print("Error: No data.")


if __name__ == "__main__":
    run()