import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("airline_performance.csv")

# Create SQLite in-memory DB
conn = sqlite3.connect(":memory:")
df.to_sql("flights", conn, index=False, if_exists="replace")

# Example SQL queries

# 1. Average Departure Delay per Airline
q1 = pd.read_sql("""
SELECT Airline, AVG(DepartureDelay) as AvgDepDelay
FROM flights
GROUP BY Airline
ORDER BY AvgDepDelay DESC
""", conn)
q2 = pd.read_sql("""
SELECT Airline, ROUND(100.0*SUM(Cancelled)/COUNT(*),2) as CancelRate
FROM flights
GROUP BY Airline
ORDER BY CancelRate DESC
q3 = pd.read_sql("""
SELECT Origin, Destination, COUNT(*) as NumFlights
FROM flights
GROUP BY Origin, Destination
ORDER BY NumFlights DESC
LIMIT 5
""", conn)
q4 = pd.read_sql("""
SELECT Origin, AVG(DepartureDelay) as AvgDepDelay, AVG(ArrivalDelay) as AvgArrDelay
FROM flights
GROUP BY Origin
ORDER BY AvgDepDelay DESC
""", conn)
print("=== Average Departure Delay per Airline ===")
print(q1)

print("\n=== Cancellation Rate per Airline ===")
print(q2)

print("\n=== Top 5 Busiest Routes ===")
print(q3)

print("\n=== Average Delay per Airport ===")
print(q4)

conn.close()

