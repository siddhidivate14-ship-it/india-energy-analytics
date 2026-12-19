# ⚡ India Energy Consumption & Demand Forecasting (2020–2026)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML%20Forecasting-F7931E?logo=scikitlearn)

An end-to-end data science and machine learning web application analyzing state-wise electricity consumption, renewable energy transition, and future power demand across **33 Indian States and Union Territories** (FY 2020–21 to FY 2025–26).

🔗 **Live Dashboard:** `[Add your Streamlit Community Cloud URL here]`

---

## 🎯 Problem Statement
India's rapid economic and industrial growth has driven a sharp rise in electricity demand alongside an accelerated shift toward renewable energy. This project provides an interactive analytics platform to:
1. Track state-wise electricity requirements, per-capita consumption, and power deficits from **2020 to 2026**.
2. Visualize India's clean energy transition across Thermal, Hydro, Renewable, and Nuclear sources.
3. Forecast future state-level energy demand (up to 5 years ahead) using machine learning models validated on chronological holdout data.

---

## ✨ Key Features
* **Interactive India Choropleth Map:** Visualize state-wise Energy Requirement (MU), Per-Capita Demand (kWh), Renewable Share (%), and Clean Energy Share (%) across financial years.
* **State Deep-Dive Analytics:** Interactive resource-mix donut charts, multi-year demand bar charts, and Top-10 state comparisons by power grid region.
* **ML Demand Forecaster:** Compare **Linear Regression** and **Random Forest Regressor** models trained on 2020–2024 data and validated on 2025–2026 actuals, displaying **MAPE** and **$R^2$ Score**.
* **Reproducible EDA Notebook:** Includes `notebooks/eda_analysis.ipynb` with national trend analysis, correlation heatmaps, and baseline modeling.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Visualization:** Plotly, Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn (Linear Regression, Random Forest Regressor)
* **Web Dashboard:** Streamlit

---

## 📂 Project Structure
```text
india-energy-analytics/
├── data/
│   ├── raw/
│   │   └── india_state_energy_consumption_2020_2026.csv
│   └── processed/
│       └── cleaned_india_energy_2020_2026.csv
├── notebooks/
│   └── eda_analysis.ipynb
├── src/
│   ├── __init__.py
│   ├── data_cleaner.py      # Data cleaning, feature engineering & GeoJSON alignment
│   ├── model.py             # Chronological train/test split & ML forecasting
│   └── charts.py            # Plotly Choropleth, Pie, Bar & Forecast charts
├── app.py                   # Main Streamlit application
├── requirements.txt
└── README.md