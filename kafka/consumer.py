from kafka import KafkaConsumer
import json
import pyodbc
from datetime import datetime

conn = pyodbc.connect(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=COGNINE-L93\\SQLEXPRESS;"
    "Database=db313;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

consumer = KafkaConsumer(
    "live-data",
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

print("Waiting for messages...")

for msg in consumer:
    raw = msg.value
    if "current_weather" not in raw:
        print("Skipping message, missing current_weather:", raw)
        continue
    temp_c = raw["current_weather"]["temperature"]
    wind = raw["current_weather"]["windspeed"]
    direction = raw["current_weather"]["winddirection"]

    transformed = {
        "TemperatureC": temp_c,
        "TemperatureF": temp_c * 9/5 + 32,
        "WindSpeed": wind,
        "WindDirection": direction,
        "City": "Hyderabad",
        "CreatedAt": datetime.utcnow()
    }

    print("Storing:", transformed)

  
    cursor.execute("""
        INSERT INTO WeatherStream
        (TemperatureC, TemperatureF, WindSpeed, WindDirection, City, CreatedAt)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        transformed["TemperatureC"],
        transformed["TemperatureF"],
        transformed["WindSpeed"],
        transformed["WindDirection"],
        transformed["City"],
        transformed["CreatedAt"]
    ))

    conn.commit()
