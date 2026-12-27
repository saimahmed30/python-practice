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
machines = {
    1: Machine(1, "motor", 90.5),
    2: Machine(2, "Pump", 80)
}

#machines[1].temp = 75
#print(machines[1].name, machines[1].check_status())

for m in machines.values():
    print(m.id, m.name, m.check_status())