from collections import Counter
import pandas as pd
import timeit
import statistics
import tracemalloc
import re

def run_elise():
    data = ""
    with open('input.txt', "r") as file:
        data = file.read()

    # PART 1
    p = re.compile(r'mul\((\d*,\d*)\)')
    matches = re.findall(p, data)
    total = 0
    for match in matches:
        a = match.split(",")
        total += int(a[0]) * int(a[1])

    print(f"Total Score: {total} (Part 1)")

    # PART 2

    def get_score(chunk, pattern):
        total = 0
        matches = re.findall(pattern, chunk)
        for match in matches:
            a = match.split(",")
            total += int(a[0]) * int(a[1])
        return total

    should_execute = True
    remainder = data
    total = 0
    while ("do()" in remainder):
        next_command = re.search(r"do\(\)|don't\(\)", remainder).group()
        split = remainder.split(next_command, 1)
        remainder = split[1]
        if should_execute:
            total += get_score(split[0], p)
        if next_command == "do()":
            should_execute = True
        if next_command == "don't()":
            should_execute = False
    if should_execute:
        total += get_score(remainder, p)

    print(f"Total Score: {total} (Part 2)")

def run_randy():
    with open("./input.txt") as f:
        data = f.read()

    # part 1
    def add_muls(input: str):
        mul_pattern = r"mul\(.[0-9]*\,[0-9]*\)"
        results = []
        a = []
        b = []
        matches = re.findall(mul_pattern, input)
        for match in matches:
            x = match.split("(")[1].split(",")
            a.append(int(x[0]))
            b.append(int(x[1].replace(")", "")))
        y = zip(a,b)
        for i,j in y:
            results.append(i*j)
        return results

    part_1 = sum(add_muls(data))
    print(f"Part 1: {part_1}")

    # part 2
    enabled_muls = []
    def find_the_muls(data):
        disabled_index = data.find("don't()")
        if disabled_index > -1:
            input = data[:disabled_index]
            muls = add_muls(input)
            for mul in muls:
                enabled_muls.append(mul)
            new_input = data[disabled_index+7:]
            enabled_index = new_input.find("do()")
            if enabled_index > -1:
                find_the_muls(new_input[enabled_index+4:])
    find_the_muls(data)
    part_2 = sum(enabled_muls)
    print(f"Part 2: {part_2}") 



num_runs = 100

# Measure time and memory for run_randy
tracemalloc.start()
times1 = timeit.repeat("run_randy()", globals=globals(), repeat=5, number=num_runs)
current, peak1 = tracemalloc.get_traced_memory()
tracemalloc.stop()
mean_time1 = statistics.mean(times1) / num_runs * 1000  # convert to milliseconds

# Measure time and memory for run_elise
tracemalloc.start()
times2 = timeit.repeat("run_elise()", globals=globals(), repeat=5, number=num_runs)
current, peak2 = tracemalloc.get_traced_memory()
tracemalloc.stop()
mean_time2 = statistics.mean(times2) / num_runs * 1000  # convert to milliseconds

# Calculate performance difference
faster_time = min(mean_time1, mean_time2)
slower_time = max(mean_time1, mean_time2)
performance_diff = ((slower_time - faster_time) / slower_time) * 100

print(f"Randy's mean execution time over {num_runs} runs: {mean_time1:.6f} ms")
print(f"Elise's mean execution time over {num_runs} runs: {mean_time2:.6f} ms")
print(f"Randy's peak memory usage: {peak1 / 1024:.2f} KB")
print(f"Elise's peak memory usage: {peak2 / 1024:.2f} KB")
print(f"The faster program is {performance_diff:.2f}% faster")
