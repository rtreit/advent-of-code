from collections import Counter
import pandas as pd
import timeit
import statistics
import tracemalloc

def run_elise():
    list1 = []
    list2 = []
    with open('../day1/input.txt', "r") as file:
        for line in file.readlines():
            a = line.strip().split()
            list1.append(int(a[0]))
            list2.append(int(a[1]))
    # PART 2 SOLUTION
    # Counter is super helpful for getting counts and is O(n) usually
    counts_list1 = Counter(list1)
    counts_list2 = Counter(list2)
    similarity_index = 0
    # we only need to add a value if it appears in both lists
    # YAY SETS
    keys = set(counts_list1.keys()).intersection(set(counts_list2.keys()))
    for key in keys:
        # we just need to know the key value and the number of times it appears in each list
        # this allows for a "1 pass" solution so we don't need to revisit every value multiple times :)
        similarity_index += key * counts_list1[key] * counts_list2[key]

        return similarity_index

def run_randy():
    with open ("../day1/input.txt", "r") as file:
        data = file.read().split("\n")
    a = []
    b = []
    x = [d.split("   ") for d in data]
    for i in x:
        a.append(int(i[0]))
        b.append(int(i[1]))
    a.sort()
    b.sort()
    df = pd.DataFrame(columns=["a", "b", "c"])
    df.a = a
    df.b = b
    df.c = abs(df.a - df.b)

    sim = []
    for i in a:
        count = 0
        for j in b:
            if i == j:
                count += 1
        sim.append(i * count)
    df["sim"] = sim
    result = df.sim.sum()
    return result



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
