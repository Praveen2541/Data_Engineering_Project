import sqlite3
import os

def load_to_db(df):
    os.makedirs("data/warehouse", exist_ok=True)
    conn = sqlite3.connect("data/warehouse/environmental_warehouse.db")
    df[["city_id", "city_name", "population", "density_sq_km"]].drop_duplicates().to_sql(
        "dim_cities", conn, if_exists="replace", index=False
    )
    df[["reading_id", "city_id", "pollutant", "value", "timestamp", "health_category"]].to_sql(
        "fact_air_quality", conn, if_exists="replace", index=False
    )
    conn.close()
