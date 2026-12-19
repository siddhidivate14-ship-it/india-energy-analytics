import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_percentage_error, r2_score


def load_data(filepath="data/processed/cleaned_india_energy_2020_2026.csv"):
    return pd.read_csv(filepath)


def train_and_forecast(df, state_name, forecast_years=5, model_type="Linear Regression"):
    """
    Trains on 2020-2024, validates on 2025, and forecasts future energy demand.
    """
    state_df = df[df["State_UT"] == state_name].sort_values("Year").copy()

    # Chronological split: Train (2020-2024), Test (2025)
    train_df = state_df[state_df["Year"] <= 2024]
    test_df = state_df[state_df["Year"] == 2025]

    features = ["Year", "Population_Millions"]
    X_train, y_train = train_df[features], train_df["Energy_Requirement_MU"]
    X_test, y_test = test_df[features], test_df["Energy_Requirement_MU"]

    if model_type == "Random Forest":
        model = RandomForestRegressor(n_estimators=100, random_state=42)
    else:
        model = LinearRegression()

    model.fit(X_train, y_train)

    # Evaluate on 2025 holdout
    test_pred = model.predict(X_test)[0]
    actual_2025 = y_test.values[0]
    mape = mean_absolute_percentage_error([actual_2025], [test_pred]) * 100

    # Refit on all available data (2020-2025) for future forecasting
    X_all, y_all = state_df[features], state_df["Energy_Requirement_MU"]
    model.fit(X_all, y_all)
    r2 = r2_score(y_all, model.predict(X_all))

    # Project population using historical mean growth rate
    pop_growth = state_df["Population_Millions"].pct_change().mean()
    last_year = int(state_df["Year"].max())
    last_pop = float(state_df["Population_Millions"].iloc[-1])

    future_rows = []
    for i in range(1, forecast_years + 1):
        yr = last_year + i
        proj_pop = round(last_pop * ((1 + pop_growth) ** i), 2)
        pred_mu = model.predict(pd.DataFrame([[yr, proj_pop]], columns=features))[0]
        future_rows.append({
            "Year": yr,
            "Financial_Year": f"{yr}-{str(yr + 1)[-2:]}",
            "Population_Millions": proj_pop,
            "Predicted_Energy_MU": round(pred_mu, 1),
        })

    forecast_df = pd.DataFrame(future_rows)
    metrics = {
        "actual_2025": actual_2025,
        "predicted_2025": round(test_pred, 1),
        "mape_2025": round(mape, 2),
        "r2_score": round(r2, 4),
    }
    return state_df, forecast_df, metrics
