'''
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'telemetry-data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for message in consumer:
    data = message.value
    temp = data['temperature']

    if temp > 35:
        print("HIGH TEMPERATURE ALERT:", data)
    else:
        print("NORMAL:", data)
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'telemetry-data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

for message in consumer:
    data = message.value
    print("recieved:",data)

    if data["temperature"]> 40:
        print("HIGH TEMPERATURE ALERT:")

from kafka import KafkaConsumer
import json

# Create Kafka Consumer
consumer = KafkaConsumer(
    'sensor-data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Waiting for messages...\n")

# Read messages continuously
for message in consumer:
    data = message.value
    print("Received:", data)
'''
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "sensor-data",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("Consumer Started...")

for message in consumer:
    data = message.value
    temperature = data["temperature"]

    print("Received:", data)

    if temperature > 70:
        print("High Temperature Alert")
    else:
        print("Normal Temperature")

