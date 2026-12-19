# ⚡ India Energy Consumption & Demand Forecasting (2020–2026)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Live%20App-FF4B4B?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Visuals-3F4F75?logo=plotly)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML%20Forecasting-F7931E?logo=scikitlearn)

An end-to-end data science and machine learning web application analyzing state-wise electricity consumption, renewable energy transition, and future power demand across **33 Indian States and Union Territories** (FY 2020–21 to FY 2025–26).

🚀 **Live Working Prototype:** [Launch Interactive Dashboard]([YOUR_LIVE_STREAMLIT_LINK_HERE](https://india-energy-analytics-mrtagptibmejxcedy44ucc.streamlit.app/))

---

## 🎯 Problem Statement
India's rapid economic and industrial growth has driven a sharp rise in electricity demand alongside an accelerated shift toward renewable energy. This project provides an interactive analytics and forecasting platform to:
1. Track state-wise electricity requirements, per-capita consumption (kWh), and power deficits from **2020 to 2026**.
2. Visualize India's clean energy transition across **Thermal, Hydro, Renewable, and Nuclear** sources.
3. Forecast future state-level energy demand (up to 5 years ahead) using machine learning models validated on chronological holdout data.

---

## 📈 Model Evaluation & Performance Metrics

Because energy demand forecasting is a **continuous regression problem**, models are evaluated using regression and forecasting metrics rather than classification metrics (such as Precision/Recall).

* **Validation Strategy:** Chronological Split — Trained on **FY 2020–21 to FY 2024–25**, tested on unseen **FY 2025–26** data across all 33 States/UTs.
* **Features Used:** `Year`, `Population_Millions`
* **Target Variable:** `Energy_Requirement_MU` (Million Units)

| Model | Forecast Accuracy (`100% - MAPE`) | Holdout $R^2$ Score | MAPE (%) | MAE (MU) | RMSE (MU) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random Forest Regressor** | **96.57%** | **0.9981** | **3.43%** | **1,574.4** | **2,347.8** |
| **Linear Regression** | **96.07%** | **0.9944** | **3.93%** | **2,107.0** | **4,054.9** |

> **Key Takeaway:** Random Forest achieved a lower overall error (**3.43% MAPE**, **96.57% forecast accuracy**) on the FY 2025–26 holdout set, while Linear Regression provides a strong, interpretable linear baseline for long-term multi-year extrapolation.

---

## ✨ Key Features
* **🗺️ Interactive India Choropleth Map:** Visualize state-wise Energy Requirement (MU), Per-Capita Demand (kWh), Renewable Share (%), and Clean Energy Share (%) across financial years.
* **📊 State Deep-Dive Analytics:** Interactive resource-mix donut charts, multi-year demand bar charts, and Top-10 state comparisons grouped by power grid region.
* **🤖 ML Demand Forecaster:** Switch dynamically between **Linear Regression** and **Random Forest**, adjust the forecast horizon (1–5 years), and inspect per-state MAPE and $R^2$ scores.
* **📓 Reproducible EDA Notebook:** Includes `notebooks/eda_analysis.ipynb` with national demand trends, correlation heatmaps, and baseline modeling.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Visualization:** Plotly, Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn (Linear Regression, Random Forest Regressor)
* **Web Framework & Deployment:** Streamlit & Streamlit Community Cloud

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
├── app.py                   # Main Streamlit dashboard
├── requirements.txt
└── README.md
