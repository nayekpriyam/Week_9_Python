from collections import defaultdict

def count_distinct_in_windows(arr, k):
    if k == 0 or k > len(arr):
        return []
    counts = defaultdict(int)
    distinct = 0
    res = []
    for i, val in enumerate(arr):
        counts[val] += 1
        if counts[val] == 1:
            distinct += 1
        if i >= k:
            left = arr[i-k]
            counts[left] -= 1
            if counts[left] == 0:
                distinct -= 1
        if i >= k - 1:
            res.append(distinct)
    return res
