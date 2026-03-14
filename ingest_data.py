import pandas as pd
import numpy as np
import json
import os

def generate_mock_data():
    os.makedirs("data/source_population", exist_ok=True)
    os.makedirs("data/source_aqi", exist_ok=True)

    cities_data = {
        "city_id": [f"LOC-{i:03d}" for i in range(1, 51)],
        "city_name": ["Berlin", "Hamburg", "Munich", "Paris", "London", "Madrid", "Tokyo", "New York", "Delhi", "Cairo"] * 5,
        "population": np.random.randint(500000, 20000000, 50).tolist(),
        "density_sq_km": np.random.randint(1000, 15000, 50).tolist()
    }
    
    with open("data/source_population/city_stats.json", "w") as f:
        json.dump(cities_data, f, indent=4)

    rows = 15000
    aqi_data = {
        "reading_id": range(1, rows + 1),
        "city_id": [f"LOC-{np.random.randint(1, 51):03d}" for _ in range(rows)],
        "pollutant": np.random.choice(["PM2.5", "PM10", "NO2", "O3"], rows),
        "value": np.random.uniform(5.0, 300.0, rows),
        "timestamp": pd.date_range(start="2026-01-01", periods=rows, freq="min")
    }
    pd.DataFrame(aqi_data).to_csv("data/source_aqi/historical_aqi.csv", index=False)

def load_aqi(): return pd.read_csv("data/source_aqi/historical_aqi.csv")
def load_population(): return pd.read_json("data/source_population/city_stats.json")
