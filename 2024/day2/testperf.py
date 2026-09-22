from collections import Counter
import pandas as pd
import timeit
import statistics
import tracemalloc

def run_elise():
    reports = []
    with open('input.txt', "r") as file:
        for line in file.readlines():
            reports.append([int(a) for a in line.strip().split(" ")])

    # PART 1 SOLUTION
    report_num = len(reports)
    min_step = 1
    max_step = 3
    step_range = range(min_step, max_step + 1)

    def is_safe_part1(report):
        level_num = len(report)
        safety_diff_range = range(min_step * level_num-1, max_step * level_num + 1)
        level_range = range(0, level_num - 1)
        # we don't actually need to check all levels, if first and last levels have a difference greater than 3*level_num 
        # or difference less than level_num, it cannot be safe
        if abs(report[0] -report[level_num - 1]) in safety_diff_range:
            # now we can actually check if it is safe
            # case 1: increasing
            if report[0] < report[level_num - 1]:
                for i in level_range:
                    if not(report[i+1] - report[i] in step_range):
                        return False
                # if we've gotten here, we know we haven't seen any unsafe conditions
                return True
            # case 2: decreasing
            else: 
                for i in level_range:
                    if not(report[i] - report[i+1] in step_range):
                        return False
                return True        
        else:
            return False
    safe_report_num = 0
    for report in reports:
        safe_report_num += is_safe_part1(report)
    print(f"There are {safe_report_num} safe reports (PART 1)")

    # PART 2
    # let's do this the dumb way

    def is_safe_part2(report):
        removed_level = False
        level_num = len(report)
        valid_step = [1,2,3]
        # check to see if it is ascending
        if not(is_mostly_ascending(report, level_num)):
            # if not, reverse it so it is ascending
            report = list(reversed(report))
        level_num = len(report)
        valid_step = [1,2,3]
        skipped_level = False
        i = 0
        while (i < level_num):
            is_safe_i = is_safe_index(i, report, valid_step)
            if not(skipped_level) and not(is_safe_i):
                report.pop(i)
                level_num = len(report)
                skipped_level = True
                i = i-1
            elif skipped_level and not(is_safe_i):
                return False
            i = i+1
        return True

    def is_mostly_ascending(report, level_num):
        if (report[1] < report[level_num -2]): 
            return True
        elif(report[2] < report[level_num - 1]):
            return True
        else:
            return False
        
    def is_safe_index(index, report, valid_step):
        if (index == 0):
            if (report[1] - report[0]) in valid_step:
                return True
            elif(report[2] - report[0]) in valid_step:
                # this indicates that while index 2 is not valid, index 1 is valid
                return True
            else: 
                return False   
        else:
            # middle case
            return  (report[index] - report[index -1] in valid_step)
        
    safe_report_num = 0
    for report in reports:
        safe_report_num += is_safe_part2(report)
    print(f"There are {safe_report_num} safe reports (PART 2)")

def run_randy():
    with open ("./input.txt", "r") as file:
        data = file.read().split("\n")

    def is_safe_report(report):
        """
        each level differs by at least one and at most three
        levels are all increasing or decreasing
        """
        # start at the beginning
        pointer = 0
        # determine if we're increasing or decreasing 
        # 1 increasing
        # -1 decreasing
        if report[0] - report[1] == 0:
            # if we're not increasing or decreasing its not safe
            return False
        elif report[0] > report[1]:
            direction = -1
        else:
            direction = 1
        while pointer < len(report)-1:
            item = report[pointer]
            next_item = report[pointer + 1]
            if (abs(item - next_item) < 1 or abs(item-next_item)> 3):
                return False
            if direction == 1:
                if (item == next_item) or (next_item < item):
                    return False
            if direction == -1:
                if (item == next_item) or (next_item > item):
                    return False            
            pointer += 1
        return True

    def dampen_unsafe_report(report):
        """
        if removing a single level makes an unsafe report safe, consider it safe
        """
        for i, _ in enumerate(report):
            report_copy = report.copy()
            report_copy.pop(i)
            if is_safe_report(report_copy):
                return True
        return False

    reports = []
    for raw_row in data:
        parsed_reports = []
        report_values = raw_row.split(" ")
        for value in report_values:
            converted_value = int(value)
            parsed_reports.append(converted_value)
        reports.append(parsed_reports)

    safe_reports = []
    unsafe_reports = []
    [safe_reports.append(report) if is_safe_report(report) else None for report in reports]
    print(f"Part 1: {len(safe_reports)}")
    [unsafe_reports.append(report) if report not in safe_reports else None for report in reports]

    dampened_reports = []
    for report in unsafe_reports:
        if dampen_unsafe_report(report):
            dampened_reports.append(report)

    print(f"Part 2: {len(safe_reports) + len(dampened_reports)}")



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
