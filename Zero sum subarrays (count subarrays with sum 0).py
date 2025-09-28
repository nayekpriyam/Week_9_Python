from collections import defaultdict

def count_zero_sum_subarrays(arr):
    prefix = 0
    counts = defaultdict(int)
    counts[0] = 1  
    total = 0
    for x in arr:
        prefix += x
        total += counts[prefix]
        counts[prefix] += 1
    return total
