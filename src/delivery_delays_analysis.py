"""
End-to-end pipeline to ingest trip data, compute delivery-time metrics,
and generate summary visualizations.
"""

import duckdb 
con = duckdb.connect("data/delivery.duckdb") 
#Local analytics database setup 
con.execute ("""CREATE OR REPLACE TABLE raw_trips AS SELECT * FROM read_parquet('data/*.parquet')""")
#Data ingestion
rows = con.execute("SELECT COUNT (*) FROM raw_trips").fetchone()[0]
#Validation that the data is there


con.execute("""
CREATE OR REPLACE TABLE deliveries AS
SELECT
  CAST(Trip_Pickup_DateTime AS TIMESTAMP)  AS pickup_time,
  CAST(Trip_Dropoff_DateTime AS TIMESTAMP) AS dropoff_time,
  Trip_Distance                             AS trip_distance,

  (epoch(CAST(Trip_Dropoff_DateTime AS TIMESTAMP))
   - epoch(CAST(Trip_Pickup_DateTime AS TIMESTAMP))) / 60.0
    AS delivery_minutes
FROM raw_trips
WHERE
  Trip_Pickup_DateTime IS NOT NULL
  AND Trip_Dropoff_DateTime IS NOT NULL
  AND Trip_Distance > 0
  AND (epoch(CAST(Trip_Dropoff_DateTime AS TIMESTAMP))
       - epoch(CAST(Trip_Pickup_DateTime AS TIMESTAMP))) BETWEEN 60 AND 10800
""")

print("Deliveries table created successfully.")

import pandas as pd

import matplotlib.pyplot as plt

preview_df = con.execute("""
SELECT
  pickup_time,
  dropoff_time,
  trip_distance,
  ROUND(delivery_minutes, 2) AS minutes
FROM deliveries
LIMIT 10
""").fetchdf()

fig, ax = plt.subplots()
ax.axis("off")
table = ax.table(
    cellText=preview_df.values,
    colLabels=preview_df.columns,
    loc="center"
)

table.scale(1, 1.2)
plt.title("Sample Delivery Records")
plt.savefig("reports/deliveries_table_preview.png", bbox_inches="tight")
plt.show()
#Saving the deliveries table preview

df = con.execute("""
SELECT
  strftime('%H', pickup_time) AS hour,
  AVG(delivery_minutes) AS avg_minutes
FROM deliveries
GROUP BY hour
ORDER BY hour
""").fetchdf()

plt.figure()
plt.plot(df["hour"], df["avg_minutes"])
plt.xlabel("Hour of Day")
plt.ylabel("Average Delivery Time (minutes)")
plt.title("Average Delivery Time by Hour of Day")
plt.savefig("reports/avg_delivery_time_by_hour.png", bbox_inches="tight")
plt.show()
#Saving the delivery time by hour figure