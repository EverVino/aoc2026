with open("test.txt", "r") as f:
    reader = f.read().strip()

WAYPOINT = "roygbv"
values = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        }
path = 0
current = "r"

for e in reader:
    added = values[e] - values[current]

    if current == e:
        added = 6
    if added < 0:
        added = added + 6 

    path += added
    current = e

print(path)
    

