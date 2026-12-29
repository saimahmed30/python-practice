import json
from fastapi import FastAPI

app = FastAPI()

def load_machines():
    with open("machines.json") as file:
        return json.load(file)

@app.get("/")
def home():
    return {"message": "Hello from my first API"}

@app.get("/machines")
def get_machines():
    machines = load_machines()
    return list(machines.values())

@app.get("/machines/{machine_id}")
def get_one_machine(machine_id: int):
    machines = load_machines()
    machine = machines.get(str(machine_id))
    if machine:
        return machine
    return {"error": "Machine not found"}