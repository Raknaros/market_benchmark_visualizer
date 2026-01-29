# 📈 Quant Portfolio Analyzer & Market Visualizer

**[English Version Below]**

## 🇪🇸 Descripción del Proyecto

Este proyecto es una herramienta de **Ciencia de Datos Financieros** diseñada para analizar, comparar y visualizar el rendimiento de activos financieros frente a un benchmark de mercado (S&P 500).

A diferencia de un simple gráfico de precios, este software implementa una metodología **Quant** profesional:
1.  **Normalización Base 100:** Permite comparar activos de distintos precios (ej. Apple vs S&P 500) simulando el crecimiento de una inversión de $100.
2.  **Métricas de Riesgo Ajustado:** Calcula automáticamente indicadores clave como **Sharpe Ratio**, **Beta**, **Volatilidad** y **Max Drawdown**.
3.  **Analista Automatizado:** Un motor lógico que interpreta los datos numéricos y genera un reporte escrito con conclusiones financieras sobre el perfil de riesgo de cada activo.

### 🚀 Características Clave
*   **Ingeniería de Datos:** Descarga y limpieza automática de datos históricos usando `yfinance`.
*   **Visualización Profesional:** Gráficos de doble panel mostrando Retorno Relativo (arriba) y Alpha/Spread (abajo).
*   **Cálculo Financiero:**
    *   *Sharpe Ratio:* Para medir el retorno ajustado al riesgo.
    *   *Beta:* Para medir la sensibilidad/correlación con el mercado.
    *   *Max Drawdown:* Para medir la peor caída histórica en el periodo.
*   **Arquitectura Modular:** Código estructurado en módulos (`src/`) separando la lógica de datos, métricas, visualización y reporte.

### 🛠️ Estructura del Proyecto
```text
market_benchmark_visualizer/
│
├── src/
│   ├── data_loader.py    # Extracción y normalización de datos (ETL)
│   ├── metrics.py        # Cálculos matemáticos (Sharpe, Beta, Volatility)
│   ├── plotter.py        # Motor de visualización (Matplotlib/Seaborn)
│   └── insights.py       # Lógica de negocio para reporte automático
│
├── main.py               # Orquestador principal
├── requirements.txt      # Dependencias
└── README.md             # Documentación
```

### ⚙️ Instalación y Uso

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/Raknaros/market_benchmark_visualizer.git
    cd market_benchmark_visualizer
    ```

2.  **Crear entorno virtual e instalar dependencias:**
    ```bash
    python -m venv venv
    # En Windows:
    .\venv\Scripts\activate
    # En macOS/Linux:
    # source venv/bin/activate
    
    # Instalar librerías:
    pip install -r requirements.txt
    ```

3.  **Ejecutar el análisis:**
    Puedes configurar los activos a analizar editando la lista `ASSETS` en `main.py`.
    ```bash
    python main.py
    ```

---

## 🇺🇸 Project Description

This project is a **Financial Data Science** tool designed to analyze, compare, and visualize asset performance against a market benchmark (S&P 500).

Going beyond simple price charting, this software implements a professional **Quant** methodology:

1.  **Base 100 Normalization:** Enables comparison of assets with different price scales (e.g., Apple vs. S&P 500) by simulating the growth of a $100 investment ("Growth of a Dollar").
2.  **Risk-Adjusted Metrics:** Automatically computes key indicators such as **Sharpe Ratio**, **Beta**, **Volatility**, and **Max Drawdown**.
3.  **Automated Analyst:** A logic engine that interprets numerical data to generate a written report with financial insights regarding the risk profile of each asset.

### 🚀 Key Features
*   **Data Engineering:** Automated fetching and cleaning of historical data using `yfinance`.
*   **Professional Visualization:** Dual-panel plotting showing Relative Return (top) and Alpha/Spread (bottom).
*   **Financial Computing:**
    *   *Sharpe Ratio:* To measure risk-adjusted returns.
    *   *Beta:* To measure market sensitivity/correlation.
    *   *Max Drawdown:* To measure the worst historical decline in the period.
*   **Modular Architecture:** Clean code structure in `src/` separating data logic, metrics, visualization, and reporting.

### 🛠️ Project Structure
```text
market_benchmark_visualizer/
│
├── src/
│   ├── data_loader.py    # Data extraction & normalization (ETL)
│   ├── metrics.py        # Math calculations (Sharpe, Beta, Volatility)
│   ├── plotter.py        # Visualization engine (Matplotlib/Seaborn)
│   └── insights.py       # Business logic for automated reporting
│
├── main.py               # Main orchestrator
├── requirements.txt      # Dependencies
└── README.md             # Documentation
```

### ⚙️ Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Raknaros/market_benchmark_visualizer.git
    cd market_benchmark_visualizer
    ```

2.  **Set up virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    # source venv/bin/activate

    # Install libraries:
    pip install -r requirements.txt
    ```

3.  **Run the analysis:**
    You can configure the assets to analyze by editing the `ASSETS` list in `main.py`.
    ```bash
    python main.py
    ```

---

**Author:** Raknaros | Economist & Data Scientist