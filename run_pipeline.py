from ingest_data import generate_mock_data, load_aqi, load_population
from transform_data import merge_data, clean_data, add_features
from load_data import load_to_db

if __name__ == "__main__":
    generate_mock_data()
    df = add_features(clean_data(merge_data(load_aqi(), load_population())))
    load_to_db(df)
    print("Pipeline Success! Warehouse created.")
