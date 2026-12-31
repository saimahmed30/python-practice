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

@app.post("/machines")
def add_machine(new_machine: dict):
    machines = load_machines()
    new_id = max(int(key) for key in machines.keys()) + 1
    new_machine["id"] = new_id
    machines[str(new_id)] = new_machine
    with open("machines.json", "w") as file:
        json.dump(machines, file, indent=4)
    return new_machine

@app.delete("/machines/{machine_id}")
def delete_machine(machine_id: int):
    machines = load_machines()
    machine = machines.pop(str(machine_id), None)
    if machine is None:
        return {"error": "Machine not found"}
    with open("machines.json", "w") as file:
        json.dump(machines, file, indent=4)
    return {"message": "Deleted", "machine": machine}

@app.patch("/machines/{machine_id}")
def update_machine(machine_id: int, updates: dict):
    machines = load_machines()
    machine = machines.get(str(machine_id))
    if machine is None:
        return {"error": "Machine not found"}
    machine.update(updates)
    machine["id"] = machine_id
    with open("machines.json", "w") as file:
        json.dump(machines, file, indent=4)
    return machine