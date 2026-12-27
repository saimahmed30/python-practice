import json

class Machine:
    def __init__(self, id, name, temp):
        self.id = id
        self.name = name
        self.temp = temp

    def check_status(self):
        if self.temp > 85.5:
            return "Warning"
        else:
            return "Running"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "temp": self.temp}

def save_machines(machines):
    data = {}
    for machine_id, machine in machines.items():
        data[machine_id] = machine.to_dict()
    with open("machines.json", "w") as file:
        json.dump(data, file, indent=4)

def load_machines():
    try:
        with open("machines.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return {
            1: Machine(1, "motor", 70),
            2: Machine(2, "Pump", 80)
        }
    machines = {}
    for machine_id, info in data.items():
        machines[int(machine_id)] = Machine(info["id"], info["name"], info["temp"])
    return machines

machines = load_machines()

for m in machines.values():
    print(m.id, m.name, m.temp, m.check_status())

save_machines(machines)
print("Saved to machines.json")