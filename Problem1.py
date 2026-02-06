from collections import Counter

def least_interval(tasks, n):
    freq = Counter(tasks)
    max_freq = max(freq.values())
    max_count = 0
    for task in freq:
        if freq[task] == max_freq:
            max_count += 1
    part_count = max_freq - 1
    part_length = n + 1
    min_time = part_count * part_length + max_count
    return max(len(tasks), min_time)
tasks = ["A", "A", "A", "B", "B", "B"]
n = 2
print(least_interval(tasks, n))