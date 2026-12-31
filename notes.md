# Roadmap Notes

## Chapter 1: Python

### 1.1 Basics
Python ek programming language hai. Hum computer ko step-by-step
instructions dete hain, computer wahi follow karta hai.

Variable matlab ek dabba (box) jisme value store hoti hai.
Naam left side, value right side.

    name = "Saim"
    age = 25
    temperature = 72.5
    is_running = True

Data types:
- str: text, hamesha quotes me. Example: "Machine-1"
- int: poora number. Example: 25
- float: decimal number. Example: 72.5
- bool: sirf True ya False

print() screen par dikhata hai.
input() user se value leta hai, lekin hamesha str deta hai.
Number chahiye to int() ya float() se convert karo.

    temp = float(input("Temperature likho: "))

### 1.2 Conditions (if / elif / else)
Condition matlab faisla. Agar ye sach hai to ye karo,
warna dusra karo.

    if temperature > 80:
        print("Danger, machine garam hai")
    elif temperature > 60:
        print("Warning")
    else:
        print("Normal")

Yaad rakho: if ke baad colon : lagta hai, aur andar wali
line par 4 spaces ka gap (indentation) hota hai.
Python me ye gap hi batata hai ki line if ke andar hai.

Comparison operators:
- == barabar hai kya (dhyaan do, ek = value dena hai, do == check karna hai)
- != barabar nahi hai
- > bada, < chhota, >= bada ya barabar, <= chhota ya barabar

### 1.3 Loops (for / while)
Loop matlab ek kaam baar-baar karna, bina code dobara likhe.

for loop: jab pata ho kitni baar chalana hai,
ya list ke har item par kaam karna hai.

    machines = ["M1", "M2", "M3"]
    for machine in machines:
        print(machine)

while loop: jab tak condition sach hai, tab tak chalao.

    count = 1
    while count <= 3:
        print(count)
        count = count + 1

Dhyaan: while me count badhana bhool gaye to loop kabhi
rukega nahi. Ise infinite loop kehte hain.

### 1.4 Functions
Function matlab ek reusable kaam. Ek baar banao,
baar-baar use karo. Jaise chai banane ki recipe ek baar
likh di, ab jab chahiye use kar lo.

    def check_temperature(temp):
        if temp > 80:
            return "Danger"
        return "Normal"

    result = check_temperature(90)
    print(result)

Samjho har hissa:
- def: function banane ka keyword
- check_temperature: function ka naam
- temp: parameter, matlab andar aane wali value
- return: jawab wapas bhejna
- check_temperature(90): function ko call karna, 90 argument hai

print aur return me farq:
- print sirf screen par dikhata hai, value aage use nahi hoti
- return value wapas deta hai, use variable me store karke
  aage kaam kar sakte ho


  ### 1.5 List
List matlab ek line me kai values. Order fixed hota hai.
Counting 0 se shuru hoti hai, 1 se nahi.

    machines = ["M1", "M2", "M3"]
    print(machines[0])   # M1, pehla item
    machines.append("M4")  # end me naya item jodo
    print(len(machines))   # total kitne items hain

### 1.6 Dictionary
Dictionary matlab key-value jodi. Jaise asal dictionary me
word dhundho to meaning milta hai, yahan key dhundho to
value milti hai.

    machine = {
        "id": 1,
        "name": "Motor-1",
        "temperature": 72.5,
        "is_running": True
    }

    print(machine["name"])        # Motor-1
    machine["temperature"] = 75.0  # value badlo
    machine["location"] = "Plant-A"  # nayi key jodo

List vs Dictionary:
- List me number se dhundhte hain: machines[0]
- Dictionary me naam se dhundhte hain: machine["name"]
- Naam se dhundhna zyada saaf aur safe hota hai

Dictionary of dictionaries: jab kai machines hon,
har machine ek dictionary, aur sab ek badi dictionary me.
Key machine ki id hai, taaki id se seedha machine mil jaye.

    machines = {
        1: {"name": "Motor-1", "temperature": 72.5},
        2: {"name": "Pump-1", "temperature": 65.0}
    }

    print(machines[2]["name"])  # Pump-1
    # pehle id 2 wali machine mili, phir uska name

Check karna ki key hai ya nahi:

    if 3 in machines:
        print(machines[3])
    else:
        print("Machine nahi mili")

Ye check zaroori hai, warna KeyError aayega aur program ruk jayega.

### 1.7 OOP (Object Oriented Programming)
OOP matlab code ko asal duniya ki cheezon jaisa banana.
Machine ek cheez hai, uski properties hain (name, temperature)
aur uske kaam hain (start, stop). OOP me dono ek jagah rehte hain.

Class matlab naksha (blueprint). Object matlab us nakse se
bani asal cheez. Ek nakse se kai machines ban sakti hain.

    class Machine:
        def __init__(self, machine_id, name, temperature):
            self.id = machine_id
            self.name = name
            self.temperature = temperature
            self.is_running = False

        def start(self):
            self.is_running = True
            print(self.name, "start ho gayi")

        def status(self):
            if self.temperature > 80:
                return "Danger"
            return "Normal"

    m1 = Machine(1, "Motor-1", 72.5)
    m2 = Machine(2, "Pump-1", 65.0)

    m1.start()
    print(m1.status())
    print(m2.name)

Har hissa samjho:
- class Machine: naksha banana shuru
- __init__: constructor. Object bante hi ye apne aap chalta hai,
  shuruaati values set karta hai
- self: ye wala object khud. self.name matlab is machine ka naam.
  m1 ke liye self matlab m1, m2 ke liye self matlab m2
- method: class ke andar wala function, jaise start() aur status()
- m1 = Machine(...): object banana. Values __init__ me jati hain
- m1.start(): dot lagakar method call karna
- m1.name: dot lagakar property padhna

Dictionary vs Object:
- Dictionary: machine["name"], sirf data, kaam alag se likhna padta hai
- Object: machine.name, data aur kaam (methods) ek saath
- Isiliye bade project me OOP use hota hai, code saaf rehta hai

### 1.8 File Handling
Problem: program band hote hi saara data gayab ho jata hai.
Solution: data file me save karo, program dobara khule to
file se padh lo. Jaise diary me likhna, yaad rehta hai.

File me likhna (write):

    with open("data.txt", "w") as file:
        file.write("Motor-1 garam hai")

File se padhna (read):

    with open("data.txt", "r") as file:
        content = file.read()
        print(content)

Har hissa samjho:
- open("data.txt", "w"): file kholo. "w" matlab write mode,
  "r" matlab read mode, "a" matlab append (end me jodo)
- with: kaam khatam hote hi file apne aap band ho jati hai.
  Hamesha with use karo, file band karna bhoolne ki tension nahi
- as file: khuli hui file ko file naam diya
- Dhyaan: "w" mode purana data mita kar naya likhta hai.
  Purana bachana hai to "a" use karo

### 1.9 JSON
JSON matlab data ko text ki shakal me likhne ka tareeka,
jo insaan bhi padh sakta hai aur program bhi.
Dictionary jaisa hi dikhta hai. Aage FastAPI me bhi
yahi JSON chalega, isiliye ye bahut important hai.

Python dictionary ko JSON file me save karna:

    import json

    machines = {
        1: {"name": "Motor-1", "temperature": 72.5}
    }

    with open("machines.json", "w") as file:
        json.dump(machines, file)

JSON file se wapas dictionary me padhna:

    with open("machines.json", "r") as file:
        machines = json.load(file)

- import json: Python ki ready-made library bulana
- json.dump(data, file): dictionary ko file me likho
- json.load(file): file se padhkar dictionary banao
- Ek chhoti baat: JSON me key hamesha text hoti hai.
  Id 1 save hoga, lekin wapas padhne par "1" ban jayega.
  Ye baat aage dhyaan rakhni hai

### 1.10 Exception Handling
Exception matlab program chalte-chalte aane wali galti,
jisse program ruk jata hai. Jaise file hi nahi hai aur
hum use padhne jayen, ya user number ki jagah text likh de.

try / except matlab: koshish karo, galti aaye to program
roko mat, sambhal lo.

    try:
        temp = float(input("Temperature likho: "))
        print("Temperature hai", temp)
    except ValueError:
        print("Galti: number likho, text nahi")

- try: risky code yahan likho
- except: galti aaye to ye chalega, program nahi rukega
- ValueError: galat type ki value, jaise "abc" ko number banana
- FileNotFoundError: file mili hi nahi
- KeyError: dictionary me wo key hai hi nahi

File padhne ka safe tareeka, pehli baar file nahi hogi:

    try:
        with open("machines.json", "r") as file:
            machines = json.load(file)
    except FileNotFoundError:
        machines = {}
        print("File nahi mili, khaali se shuru karte hain")

Ye pattern hum asal code me use karenge.
Pehli baar file nahi hai, to khaali dictionary se shuru.
Baad me file hai, to purana data wapas aa jayega.

## Chapter 3: Git and GitHub

Git tracks changes in my code, like save points in a game.
GitHub is the online place where I store a copy of my code.

Main commands:
- git status: check what has changed
- git add .: mark all changed files for saving
- git commit -m "message": save a snapshot with a message
- git push: upload my commits to GitHub
- git pull: download new changes from GitHub
- git log: see history of commits
- git diff: see exactly what changed in a file
- git clone <url>: download a full copy of a repo

Normal workflow:
1. Write code
2. git add .
3. git commit -m "what I did"
4. git push

Clone vs pull:
- clone: first time only, makes a new copy of the repo
- pull: after that, updates my existing copy

## Chapter 4: REST APIs and FastAPI

API means my program can talk to other programs.
Example: an app asks the server for the machines list,
and the server replies in JSON.

- FastAPI: used to build the API
- Uvicorn: the server that runs the API
- venv: a separate box for this project's libraries

Setup commands:
    python3 -m venv venv
    source venv/bin/activate
    pip install fastapi uvicorn

After activating, the prompt shows (venv).

## FastAPI CRUD - Machines API

### Venv rule
- Install = only once: `pip install fastapi uvicorn`
- Activate = every new terminal:
  cd ~/python-practice
  source venv/bin/activate
- (venv) showing = inside venv. No (venv) = uvicorn not found error.
- Run server: `uvicorn main:app --reload`
- Uvicorn terminal is busy. Use a new terminal for Git commands.

### CRUD operations
- GET /machines = read all machines
- GET /machines/{id} = read one machine
- POST /machines = add new machine (body: {"name": "Fan", "temp": 60})
- PATCH /machines/{id} = update only sent fields (body: {"temp": 65})
- DELETE /machines/{id} = remove machine
- Test POST/PATCH/DELETE from http://127.0.0.1:8000/docs (Try it out -> Execute)
- Browser address bar only sends GET.

### Important code ideas
- load_machines() = helper function, opens machines.json and returns dict
- JSON keys are always text: key is "1", not 1. So use str(machine_id)
- list(machines.values()) = only machine data, without keys
- machines.get(key) = returns None if not found, no crash
- machines.pop(key, None) = removes and returns value, None if not found
- machine.update(updates) = merge updates, other fields stay same
- open file "w" mode = erase old, write new full data
- json.dump(data, file, indent=4) = save dict as readable JSON

### Git
- .gitignore contains: venv/ and __pycache__/ (never push these)
- Untracked = new file, Git not saving yet
- Modified = old file changed after last commit
- git add main.py machines.json  (check spelling! machine != machines)
- git commit -m "message"
- git push

### requirements.txt
- pip freeze > requirements.txt  (list installed packages with versions)
- pip install -r requirements.txt  (install all on new laptop)
- Dependencies = packages that my packages need (pydantic, starlette)