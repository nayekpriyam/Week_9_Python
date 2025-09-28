from collections import defaultdict

def count_pairs_with_sum(arr, target):
    counts = defaultdict(int)
    pairs = 0
    for x in arr:
        complement = target - x
        if complement in counts:
            pairs += counts[complement]
        counts[x] += 1
    return pairs
