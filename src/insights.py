import pandas as pd


def generate_market_report(metrics_df: pd.DataFrame, benchmark_col: str):
    """
    Toma la tabla de métricas y genera un análisis escrito automático.
    """
    print("\n--- 🤖 ANALISTA AUTOMATIZADO ---")

    # 1. Identificar al Ganador (Mejor Sharpe)
    best_asset = metrics_df.index[0]  # Ya viene ordenado por Sharpe
    best_sharpe = metrics_df.loc[best_asset, 'Sharpe Ratio']

    print(f"\n🏆 EL GANADOR: {best_asset}")
    print(f"Este activo ofreció el mejor retorno ajustado al riesgo (Sharpe: {best_sharpe:.2f}).")
    if best_sharpe > 1.0:
        print("Calificación: EXCELENTE (>1.0). El retorno justifica plenamente la volatilidad asumida.")
    elif best_sharpe > 0.5:
        print("Calificación: BUENO. Supera la tasa libre de riesgo con margen decente.")
    else:
        print("Calificación: POBRE. Apenas compensa el riesgo tomado.")

    # 2. Análisis de Volatilidad y Beta (El "Susto")
    for ticker in metrics_df.index:
        if ticker == benchmark_col: continue  # Saltamos al benchmark

        beta = metrics_df.loc[ticker, 'Beta']
        vol = metrics_df.loc[ticker, 'Volatility (Ann.)']
        dd = metrics_df.loc[ticker, 'Max Drawdown']

        print(f"\n➡️ Análisis de {ticker}:")

        # Criterio de Beta
        if beta > 1.2:
            print(f"   - Es un activo AGRESIVO (Beta {beta:.2f}). Se mueve mucho más fuerte que el mercado.")
        elif beta < 0.8:
            print(f"   - Es un activo DEFENSIVO (Beta {beta:.2f}). Resiste mejor las caídas del mercado.")
        else:
            print(f"   - Se mueve EN SINTONÍA con el mercado (Beta {beta:.2f}).")

        # Criterio de Drawdown (Dolor)
        if dd < -0.30:  # Si cayó más del 30%
            print(f"   ⚠️ ADVERTENCIA DE RIESGO: Sufrió una caída severa del {dd:.1%} en el periodo.")
            print("      Este activo no es apto para corazones débiles o plazos cortos.")
        else:
            print(f"   - Gestión de caídas controlada (Max Drawdown: {dd:.1%}).")