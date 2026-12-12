with open("input.txt", "r") as f:
    reader = list(f.read().strip())

values = {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        }
path = 0
current = "r"

reader.sort(key=lambda x: values[x], reverse=True)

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
