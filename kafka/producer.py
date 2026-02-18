import requests
import json
import time
from kafka import KafkaProducer

producer=KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v:json.dumps(v).encode('utf-8')
)

url="https://api.open-meteo.com/v1/forecast"
params={
    "latitude":17.38,
    "longitude":78.48,
   
    "current_weather":True
}

while True:
    response=requests.get(url,params=params)
    data=response.json()
    producer.send("live-data",data)
    producer.flush()
    print("sent:",data)
    time.sleep(10)