
'''
from tasks import process_alert
devices=[
	("sensor1",35)
	("sensor2",55)
	("sensor3",25)
]
for d, t in devices:
	process_alert.delay(d,t)
	print("All alert submited")

from celery import Celery


import time

app = Celery(


    'monitoring',


    broker='redis://localhost:6379/0'


)
 


@app.task


def
analyze_sensor(device, temp):


 


    print(f"Analyzing {device}")


 


    time.sleep(3)


 


    if temp > 45:


        print(f"CRITICAL ALERT from
{device}")


    elif temp > 35:


        print(f"WARNING from
{device}")


    else:


        print(f"{device} Safe")

producer.py


from tasks import
analyze_sensor


import random
devices =
["sensor1", "sensor2", "sensor3"]
for device in devices:


 


    temp = random.randint(25, 55)


 


    analyze_sensor.delay(device, temp)


 


    print(f"Submitted {device} ->
{temp}")



from tasks1 import analyze_sensor
import random

devices = ["sensor1", "sensor2", "sensor3"]

for device in devices:

    temp = random.randint(25, 55)

    analyze_sensor.delay(device, temp)

    print(f"Submitted {device} -> {temp}")


'''





















































































































'''
from tasks import analyze_sensor
import random

devices = ["sensor1", "sensor2", "sensor3"]

for device in devices:

    temp = random.randint(25, 55)

    analyze_sensor.delay(device, temp)

    print(f"Submitted {device} -> {temp}")

'''
from kafka import KafkaProducer
import json
import random
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

while True:
    data = {
        "sensor_id": "sensor1",
        "temperature": random.randint(20, 100)
    }

    producer.send("sensor-data", value=data)
    producer.flush()

    print("Produced:", data)
    time.sleep(2)































tasks


