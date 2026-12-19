import os
import json
import plotly.express as px
import plotly.graph_objects as go

INDIA_GEOJSON_URL = (
    "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/"
    "raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"
)


def plot_india_choropleth(df_year, metric_col, title, geojson_path="data/india_states.geojson"):
    """Renders an interactive India state-wise choropleth map using local or remote GeoJSON."""
    if os.path.exists(geojson_path):
        with open(geojson_path, "r", encoding="utf-8") as f:
            geojson_data = json.load(f)
    else:
        geojson_data = INDIA_GEOJSON_URL

    fig = px.choropleth(
        df_year,
        geojson=geojson_data,
        featureidkey="properties.ST_NM",
        locations="GeoJSON_State",
        color=metric_col,
        hover_name="State_UT",
        hover_data=["Region", "Population_Millions", "Renewable_Share_Pct"],
        color_continuous_scale="YlOrRd",
        title=title,
    )
    fig.update_geos(fitbounds="locations", visible=False)
    fig.update_layout(margin={"r": 0, "t": 45, "l": 0, "b": 0}, height=520)
    return fig


def plot_resource_pie(state_row, state_name, fy):
    labels = ["Thermal", "Hydro", "Renewable", "Nuclear"]
    values = [
        state_row["Thermal_Share_Pct"],
        state_row["Hydro_Share_Pct"],
        state_row["Renewable_Share_Pct"],
        state_row["Nuclear_Share_Pct"],
    ]
    return px.pie(
        names=labels,
        values=values,
        title=f"Energy Resource Mix — {state_name} ({fy})",
        hole=0.35,
    )


def plot_state_demand_bar(state_hist, state_name):
    return px.bar(
        state_hist,
        x="Financial_Year",
        y="Energy_Requirement_MU",
        text_auto=".3s",
        title=f"Annual Energy Requirement — {state_name} (2020–2026)",
        labels={"Energy_Requirement_MU": "Energy Requirement (MU)", "Financial_Year": "Financial Year"},
    )


def plot_top_states(df_year, fy, top_n=10):
    top_df = df_year.nlargest(top_n, "Energy_Requirement_MU")
    return px.bar(
        top_df,
        x="State_UT",
        y="Energy_Requirement_MU",
        color="Region",
        title=f"Top {top_n} Energy-Consuming States ({fy})",
        labels={"Energy_Requirement_MU": "Energy Requirement (MU)", "State_UT": "State"},
    )


def plot_forecast(state_df, forecast_df, state_name, model_choice):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=state_df["Financial_Year"],
        y=state_df["Energy_Requirement_MU"],
        mode="lines+markers",
        name="Historical Actual (2020–2026)",
        line=dict(color="#1f77b4", width=3),
    ))
    fig.add_trace(go.Scatter(
        x=forecast_df["Financial_Year"],
        y=forecast_df["Predicted_Energy_MU"],
        mode="lines+markers",
        name=f"{model_choice} Forecast",
        line=dict(color="#ff7f0e", width=3, dash="dash"),
    ))
    fig.update_layout(
        title=f"Energy Demand Forecast — {state_name}",
        xaxis_title="Financial Year",
        yaxis_title="Energy Requirement (MU)",
    )
    return fig
