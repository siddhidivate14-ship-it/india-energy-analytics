import os
import pandas as pd

# Mapping to match standard India GeoJSON ST_NM properties
GEOJSON_STATE_MAP = {
    "Delhi": "NCT of Delhi",
    "Jammu & Kashmir": "Jammu & Kashmir",
    "Dadra & Nagar Haveli and Daman & Diu": "Dadra and Nagar Haveli and Daman and Diu",
    "Odisha": "Odisha",
}


def clean_energy_data(
    raw_path="data/raw/india_state_energy_consumption_2020_2026.csv",
    output_path="data/processed/cleaned_india_energy_2020_2026.csv",
):
    """Cleans raw dataset, engineers clean-energy features, and aligns state names."""
    df = pd.read_csv(raw_path)

    # Drop duplicates and sort chronologically
    df = df.drop_duplicates(subset=["State_UT", "Year"]).sort_values(["State_UT", "Year"]).reset_index(drop=True)

    # Derived features
    df["Clean_Energy_Share_Pct"] = (
        df["Hydro_Share_Pct"] + df["Renewable_Share_Pct"] + df["Nuclear_Share_Pct"]
    ).round(1)

    df["YoY_Demand_Growth_Pct"] = (
        df.groupby("State_UT")["Energy_Requirement_MU"].pct_change() * 100
    ).round(2)

    # GeoJSON-aligned state name column
    df["GeoJSON_State"] = df["State_UT"].replace(GEOJSON_STATE_MAP)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned dataset saved to {output_path} ({len(df)} rows, {df.shape[1]} columns).")
    return df


if __name__ == "__main__":
    clean_energy_data()
