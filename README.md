# Global Air Quality vs. Urban Population Data Pipeline

## Overview

This project implements a data engineering pipeline focused on analyzing the relationship between global air quality and urban population. The pipeline ingests mock data for air quality index (AQI) readings and city population statistics, transforms the data through cleaning and feature engineering, and loads it into a SQLite data warehouse. The warehouse uses a star schema with dimension and fact tables to support analytical queries.

The project fulfills five key business objectives related to environmental health risks, population density correlations, air quality trends, per-capita pollution, and pollutant comparisons in urban areas. These objectives are implemented through predefined SQL queries that can be executed against the warehouse.

## Features

- **Data Ingestion**: Generates and loads mock AQI data (CSV) and population data (JSON)
- **Data Transformation**: Merges datasets, removes duplicates, adds health categories based on AQI values
- **Data Loading**: Stores data in SQLite with `dim_cities` and `fact_air_quality` tables
- **Business Queries**: 5 SQL queries in `business_objectives.sql` for analytical insights
- **Extensible**: Easy to modify for real data sources or additional transformations

## Prerequisites

- Python 3.6 or higher
- Required Python libraries: `pandas`, `numpy` (SQLite is built-in with Python)

## Installation

1. **Clone or Download the Project**:
   - Download the project files to your local machine, e.g., to `C:\Users\dandu\Data_Engineering`.

2. **Install Dependencies**:
   - Open a terminal (e.g., PowerShell or Command Prompt) in the project directory.
   - Run: `pip install pandas numpy`
   - If you encounter permission issues, use `pip install --user pandas numpy`.

3. **Verify Installation**:
   - Run `python -c "import pandas, numpy; print('Dependencies installed')"` to confirm.

## Running the Project

Follow these steps to execute the data pipeline:

1. **Navigate to the Project Directory**:
   - Open a terminal and change to the project folder: `cd C:\Users\dandu\Data_Engineering`

2. **Run the Pipeline**:
   - Execute: `python run_pipeline.py`
   - This script will:
     - Generate mock data files in `data/source_aqi/` and `data/source_population/`.
     - Load, transform, and merge the data.
     - Create the SQLite warehouse at `data/warehouse/environmental_warehouse.db`.
   - Expected output: "Pipeline Success! Warehouse created."

3. **Verify the Warehouse**:
   - Use a SQLite browser (e.g., DB Browser for SQLite) or command-line tool to open `data/warehouse/environmental_warehouse.db`.
   - Check tables: `dim_cities` (city details) and `fact_air_quality` (AQI readings).

4. **Run Business Queries**:
   - Open `business_objectives.sql` in a SQL editor or SQLite client.
   - Connect to `data/warehouse/environmental_warehouse.db`.
   - Execute the queries one by one to view results for each business objective.
   - Objectives include:
     - Assessing health risks in urban areas.
     - Analyzing density-air quality correlations.
     - Monitoring time-based trends.
     - Identifying per-capita pollution.
     - Comparing pollutants in high-density cities.

## Project Structure

- `ingest_data.py`: Handles data generation and loading.
- `transform_data.py`: Performs data merging, cleaning, and feature addition.
- `load_data.py`: Loads transformed data into the SQLite warehouse.
- `run_pipeline.py`: Main script to execute the full pipeline.
- `business_objectives.sql`: SQL queries for business analysis.
- `data/`: Directory for source data and warehouse.
  - `source_aqi/`: AQI CSV data.
  - `source_population/`: Population JSON data.
  - `warehouse/`: SQLite database.

## Troubleshooting

- **Import Errors**: Ensure Python is in your PATH and dependencies are installed.
- **File Not Found**: Run `run_pipeline.py` first to generate data files.
- **Database Issues**: Delete `data/warehouse/environmental_warehouse.db` and re-run the pipeline if needed.
- **Python Version**: Use Python 3.x; check with `python --version`.

