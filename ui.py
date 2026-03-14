import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from datetime import datetime

# Connect to the warehouse database
conn = sqlite3.connect('data/warehouse/environmental_warehouse.db')

# SQL Queries for Business Objectives
query_1 = """
SELECT c.city_name, AVG(f.value) AS avg_aqi, c.population,
       CASE
           WHEN AVG(f.value) > 150 AND c.population > 5000000 THEN 'High Risk'
           WHEN AVG(f.value) BETWEEN 50 AND 150 THEN 'Moderate Risk'
           ELSE 'Low Risk'
       END AS risk_level
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
GROUP BY c.city_id, c.city_name, c.population
ORDER BY avg_aqi DESC
LIMIT 10;
"""

query_2 = """
SELECT
    CASE
        WHEN c.density_sq_km < 2000 THEN 'Low Density'
        WHEN c.density_sq_km BETWEEN 2000 AND 5000 THEN 'Medium Density'
        ELSE 'High Density'
    END AS density_category,
    AVG(f.value) AS avg_aqi,
    COUNT(*) AS reading_count
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
GROUP BY density_category
ORDER BY avg_aqi DESC;
"""

query_3 = """
SELECT c.city_name,
       strftime('%Y-%m', f.timestamp) AS month,
       AVG(f.value) AS monthly_avg_aqi
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
WHERE c.city_id IN (
    SELECT city_id
    FROM fact_air_quality
    GROUP BY city_id
    ORDER BY AVG(value) DESC
    LIMIT 5
)
GROUP BY c.city_name, month
ORDER BY c.city_name, month;
"""

query_4 = """
SELECT c.city_name,
       AVG(f.value) / c.population * 1000000 AS aqi_per_million_people,
       AVG(f.value) AS avg_aqi,
       c.population
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
GROUP BY c.city_id, c.city_name, c.population
ORDER BY aqi_per_million_people DESC
LIMIT 10;
"""

query_5 = """
SELECT c.city_name,
       f.pollutant,
       AVG(f.value) AS avg_value,
       COUNT(*) AS measurement_count
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
WHERE c.density_sq_km > 5000
GROUP BY c.city_name, f.pollutant
ORDER BY c.city_name, avg_value DESC;
"""

def run_query(query):
    return pd.read_sql_query(query, conn)

def add_health_category(value):
    if value > 150:
        return "Unhealthy"
    elif value > 50:
        return "Moderate"
    else:
        return "Good"

# Streamlit App
st.title("Global Air Quality vs. Urban Population Dashboard")

# Objective 1
st.header("Objective 1: Assess Environmental Health Risks in Urban Areas")
df1 = run_query(query_1)
st.dataframe(df1)
fig1 = px.bar(df1, x='city_name', y='avg_aqi', color='risk_level', title="Average AQI by City with Risk Levels")
st.plotly_chart(fig1)

# Objective 2
st.header("Objective 2: Analyze Correlation Between Population Density and Air Quality")
df2 = run_query(query_2)
st.dataframe(df2)
fig2 = px.bar(df2, x='density_category', y='avg_aqi', title="Average AQI by Density Category")
st.plotly_chart(fig2)

# Objective 3
st.header("Objective 3: Monitor Air Quality Trends Over Time")
df3 = run_query(query_3)
st.dataframe(df3)
fig3 = px.line(df3, x='month', y='monthly_avg_aqi', color='city_name', title="Monthly AQI Trends for Top Polluted Cities")
st.plotly_chart(fig3)

# Objective 4
st.header("Objective 4: Identify Cities with Highest Pollution per Capita")
df4 = run_query(query_4)
st.dataframe(df4)
fig4 = px.scatter(df4, x='population', y='aqi_per_million_people', size='avg_aqi', hover_name='city_name', title="AQI per Million People vs Population")
st.plotly_chart(fig4)

# Objective 5
st.header("Objective 5: Compare Air Quality Across Different Pollutants in High-Density Areas")
df5 = run_query(query_5)
st.dataframe(df5)
fig5 = px.bar(df5, x='city_name', y='avg_value', color='pollutant', title="Average Pollutant Values in High-Density Cities")
st.plotly_chart(fig5)

# Update Section
st.header("Update Database: Add New AQI Reading")
cities = run_query("SELECT city_id, city_name FROM dim_cities")
city_options = dict(zip(cities['city_id'], cities['city_name']))

with st.form("add_reading_form"):
    selected_city = st.selectbox("Select City", options=city_options.keys(), format_func=lambda x: city_options[x])
    pollutant = st.selectbox("Pollutant", ["PM2.5", "PM10", "NO2", "O3"])
    value = st.number_input("AQI Value", min_value=0.0, step=0.1)
    timestamp = st.date_input("Timestamp", value=datetime.now())
    submitted = st.form_submit_button("Add Reading")

    if submitted:
        # Get next reading_id
        max_id = run_query("SELECT MAX(reading_id) FROM fact_air_quality").iloc[0,0] or 0
        new_id = max_id + 1
        health_cat = add_health_category(value)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO fact_air_quality (reading_id, city_id, pollutant, value, timestamp, health_category)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (new_id, selected_city, pollutant, value, str(timestamp), health_cat))
        conn.commit()
        st.success("New reading added successfully! Refresh the page to see updates.")