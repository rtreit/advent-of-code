map_table = {
    "r": 
    {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6
    },
    "o": 
    {
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
        "r": 5,
        "o": 6,
    },
    "y": 
    {
        "g": 1,
        "b": 2,
        "v": 3,
        "r": 4,
        "o": 5,
        "y": 6,        
    },
    "g": 
    {
        "b": 1,
        "v": 2,
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,        
    },
    "b": 
    {
        "v": 1,
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,        
    },
    "v": 
    {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,        
        "v": 6,
    }                 
}

rearranged = []

def current_max(input, current_table):
    max_distance = (0, 0)
    for i in input:
        x = current_table[i]
        if x > max_distance[1]:
            max_distance = (i, x)
    return max_distance

def arrange(input, current_position):
    input_length = len(input)
    input = list(input)
    try:
        while len(rearranged) < input_length:
            cm = current_max(input, map_table[current_position])
            max_key = cm[0]
            rearranged.append(max_key)
            input.remove(max_key)
            current_position = rearranged[len(rearranged)-1]
    except Exception as e:
        print(e)
    return rearranged

def solve():
    with open("input.txt") as f:
        current_position = "r"
        distances = []
        input = []
        for character in f.read():
            input.append(character)
        input = arrange(input, "r")
        for i in input:
            x = map_table[current_position][i]
            distances.append(x)
            current_position = i
    return sum(distances)

a = solve()
print(a)