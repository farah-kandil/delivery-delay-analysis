# Delivery Delay Analysis (Last-Mile Proxy)

## Overview
This project analyzes delivery-time patterns using large-scale transportation data as a proxy for last-mile delivery operations. The goal is to identify how delivery duration varies throughout the day and highlight congestion-related delay patterns.

## Data
- NYC taxi trip records (Parquet format)
- Millions of rows processed locally
- Taxi trips are used as a proxy for delivery routes

## Approach
- Ingested raw Parquet data into a local analytics database (DuckDB)
- Cleaned and validated timestamp and distance fields
- Engineered a delivery-time metric (minutes per trip)
- Filtered out invalid and extreme records
- Analyzed average delivery time by hour of day
- Generated visual outputs for reporting

## Key Insight
Average delivery time increases during peak afternoon hours, suggesting congestion effects consistent with last-mile delivery delays.

## Outputs
- **Average delivery time by hour of day** (visualized)
- **Sample table of processed delivery records**

## Tools Used
- Python
- SQL
- DuckDB
- Pandas
- Matplotlib

## How to Run
```bash
python src/delivery_delay_analysis.py
