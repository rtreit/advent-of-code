with open("test.txt") as f:
    lines = f.readlines()
    input = [line.strip("\n") for line in lines]

rows = len(input)
cols = len(input[0])

print(input)
