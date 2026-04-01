-- Create schemas for the data warehouse
CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS marts;

-- Note: The Python script generate_seed_data.py will handle
-- the table creation and insertion of initial data into the `raw` schema 
-- via pandas's to_sql method. We only need the schemas available.

-- Airflow database setup
CREATE USER airflow WITH PASSWORD 'airflow';
CREATE DATABASE airflow;
GRANT ALL PRIVILEGES ON DATABASE airflow TO airflow;
ALTER DATABASE airflow OWNER TO airflow;

-- Grant usage on schemas to admin and airflow
GRANT ALL ON SCHEMA raw TO admin;
GRANT ALL ON SCHEMA staging TO admin;
GRANT ALL ON SCHEMA marts TO admin;
