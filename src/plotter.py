import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_performance_comparison(df_base100: pd.DataFrame, benchmark: str):
    sns.set_theme(style="darkgrid")  # Cambio de estilo a uno más financiero

    # Figura principal
    plt.figure(figsize=(14, 7))

    # Bucle para graficar CADA columna en el DataFrame
    for col in df_base100.columns:
        if col == benchmark:
            # El benchmark se pinta diferente (negro, punteado, más grueso)
            plt.plot(df_base100.index, df_base100[col], label=f'{col} (Benchmark)',
                     color='black', linestyle='--', linewidth=2, alpha=0.7)
        else:
            # Los demás activos
            plt.plot(df_base100.index, df_base100[col], label=col, linewidth=1.5)

    plt.title('Performance Comparativa (Base 100 = Inicio)', fontsize=16)
    plt.ylabel('Crecimiento de la Inversión ($100 iniciales)')
    plt.legend(loc='upper left')

    # Formatear eje Y con signo de dólar (opcional)
    current_values = plt.gca().get_yticks()
    plt.gca().set_yticklabels([f'${x:,.0f}' for x in current_values])

    plt.tight_layout()
    plt.show()