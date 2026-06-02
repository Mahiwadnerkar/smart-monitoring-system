import random
import time
from kafka import KafkaProducer
import json

# Create Kafka Producer
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Continuously generate sensor data
while True:
    # Random temperature value
    temp = random.randint(20, 100)

    # Create JSON data
    data = {
        "temperature": temp
    }

    # Print data on console
    print("Sending:", data)

    # Send data to Kafka topic
    producer.send("sensor-data", data)

    # Wait for 2 seconds
    time.sleep(2)