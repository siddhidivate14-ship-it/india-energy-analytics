import streamlit as st
from src.model import load_data, train_and_forecast
from src.charts import (
    plot_india_choropleth,
    plot_resource_pie,
    plot_state_demand_bar,
    plot_top_states,
    plot_forecast,
)

st.set_page_config(page_title="India Energy Consumption (2020–2026)", layout="wide")

st.title("⚡ India Energy Consumption & Demand Forecasting (2020–2026)")
st.markdown("State-wise electricity analytics, renewable transition tracking, and ML demand prediction.")

df = load_data()

# Sidebar Controls
st.sidebar.header("Dashboard Controls")
states = sorted(df["State_UT"].unique())
default_idx = states.index("Maharashtra") if "Maharashtra" in states else 0
selected_state = st.sidebar.selectbox("Select State / UT", states, index=default_idx)
selected_fy = st.sidebar.selectbox("Select Financial Year", sorted(df["Financial_Year"].unique(), reverse=True))
model_choice = st.sidebar.radio("ML Forecasting Model", ["Linear Regression", "Random Forest"])
forecast_horizon = st.sidebar.slider("Forecast Horizon (Years)", 1, 5, 4)

state_year_row = df[(df["State_UT"] == selected_state) & (df["Financial_Year"] == selected_fy)].iloc[0]

# Top KPI Cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Energy Requirement", f"{state_year_row['Energy_Requirement_MU']:,.0f} MU")
col2.metric("Per-Capita Demand", f"{state_year_row['Per_Capita_Requirement_kWh']:,.1f} kWh")
col3.metric("Renewable Share", f"{state_year_row['Renewable_Share_Pct']:.1f}%")
col4.metric("Power Deficit", f"{state_year_row['Deficit_Pct']:.2f}%")

tab1, tab2, tab3, tab4 = st.tabs(["🗺️ India Map", "📊 State Deep-Dive", "🤖 ML Demand Forecast", "📁 Dataset"])

# --- TAB 1: India Choropleth Map ---
with tab1:
    map_metric = st.selectbox(
        "Select Metric to Visualize on Map",
        ["Energy_Requirement_MU", "Per_Capita_Requirement_kWh", "Renewable_Share_Pct", "Clean_Energy_Share_Pct"],
    )
    df_year = df[df["Financial_Year"] == selected_fy]
    fig_map = plot_india_choropleth(
        df_year,
        metric_col=map_metric,
        title=f"India State-Wise {map_metric.replace('_', ' ')} ({selected_fy})",
    )
    st.plotly_chart(fig_map, use_container_width=True)

# --- TAB 2: State Deep-Dive ---
with tab2:
    c1, c2 = st.columns(2)
    c1.plotly_chart(plot_resource_pie(state_year_row, selected_state, selected_fy), use_container_width=True)

    state_hist = df[df["State_UT"] == selected_state].sort_values("Year")
    c2.plotly_chart(plot_state_demand_bar(state_hist, selected_state), use_container_width=True)

    st.plotly_chart(plot_top_states(df[df["Financial_Year"] == selected_fy], selected_fy), use_container_width=True)

# --- TAB 3: ML Demand Forecast ---
with tab3:
    state_df, forecast_df, metrics = train_and_forecast(
        df, selected_state, forecast_years=forecast_horizon, model_type=model_choice
    )
    m1, m2, m3 = st.columns(3)
    m1.metric("2025-26 Validation Error (MAPE)", f"{metrics['mape_2025']}%")
    m2.metric("Model Fit (R² Score)", f"{metrics['r2_score']}")
    m3.metric(
        f"Forecast ({forecast_df['Financial_Year'].iloc[-1]})",
        f"{forecast_df['Predicted_Energy_MU'].iloc[-1]:,.0f} MU",
    )

    st.plotly_chart(plot_forecast(state_df, forecast_df, selected_state, model_choice), use_container_width=True)
    st.dataframe(forecast_df, use_container_width=True)

# --- TAB 4: Dataset Explorer ---
with tab4:
    st.dataframe(df, use_container_width=True)
    st.download_button(
        label="Download Cleaned CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="cleaned_india_energy_2020_2026.csv",
        mime="text/csv",
    )
