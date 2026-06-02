'''
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello API from Docker"}


from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Monitoring API Running"}

@app.get("/status")
def status():
    return {"status": "System Running"}


from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Monitoring API Running"}

@app.get("/status")
def status():

    temperature = random.randint(20, 100)

    return {
        "temperature": temperature
    }
'''
from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Monitoring API Running"}

@app.get("/status")
def status():
    temperature = random.randint(20, 100)

    return {
        "sensor_id": "sensor1",
        "temperature": temperature
    }