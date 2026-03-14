import pandas as pd

def merge_data(aqi, population): return aqi.merge(population, on="city_id")
def clean_data(df): return df.drop_duplicates().dropna()
def add_features(df):
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["health_category"] = df["value"].apply(
        lambda x: "Unhealthy" if x > 150 else "Moderate" if x > 50 else "Good"
    )
    return df
