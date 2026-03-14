-- Business Objectives for Global Air Quality vs. Urban Population Data Pipeline
-- Each objective is fulfilled by a SQL query against the warehouse database (environmental_warehouse.db)
-- Tables: dim_cities (city_id, city_name, population, density_sq_km)
--         fact_air_quality (reading_id, city_id, pollutant, value, timestamp, health_category)

-- Objective 1: Assess Environmental Health Risks in Urban Areas
-- Query: Identify cities with high average AQI and large populations, categorized by risk level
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

-- Objective 2: Analyze Correlation Between Population Density and Air Quality Trends
-- Query: Calculate average AQI per density range and show correlation trend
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

-- Objective 3: Monitor Air Quality Trends Over Time
-- Query: Show monthly average AQI trends for top polluted cities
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

-- Objective 4: Identify Cities with Highest Pollution per Capita
-- Query: Calculate AQI per capita (normalized by population) for each city
SELECT c.city_name,
       AVG(f.value) / c.population * 1000000 AS aqi_per_million_people,
       AVG(f.value) AS avg_aqi,
       c.population
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
GROUP BY c.city_id, c.city_name, c.population
ORDER BY aqi_per_million_people DESC
LIMIT 10;

-- Objective 5: Compare Air Quality Across Different Pollutants in High-Density Areas
-- Query: Analyze pollutant distribution and averages in high-density cities
SELECT c.city_name,
       f.pollutant,
       AVG(f.value) AS avg_value,
       COUNT(*) AS measurement_count
FROM dim_cities c
JOIN fact_air_quality f ON c.city_id = f.city_id
WHERE c.density_sq_km > 5000
GROUP BY c.city_name, f.pollutant
ORDER BY c.city_name, avg_value DESC;