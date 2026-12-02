# find the 3 most common entries in the puzzle input and multiply them together

with open("input.txt") as f:
    input = [int(x) for x in f]
input.sort()
counts = {}
ids = []
for i in range(0, len(input)):
    try:
        current = input[i]
        counts[input[i]] = counts[input[i]]+1
    except Exception as e:
        counts[input[i]] = 0
vals = list(counts.values())
vals.sort(reverse=False)
print(vals)
top = vals[0:3]
items = counts.items()
for item in items:
    if item[1] in(top):
        ids.append(item[0])
result = ids[0] * ids[1] * ids[2]
print(result)