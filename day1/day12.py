with open("input1.txt", "r")  as f:
    reader = f.read().strip().splitlines()
counter = {}
reader = [int(e) for e in reader]
for e in reader:
    if e not in counter:
        counter[e] = 0
    counter[e] += 1
keys = list(counter.keys())
keys.sort(key= lambda x: counter[x], reverse=True)
print(keys[-1]*keys[-3]*keys[-2])


