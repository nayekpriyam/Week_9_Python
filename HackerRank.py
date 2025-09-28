from collections import Counter

def can_construct_ransom(magazine, ransom):
    mag_count = Counter(magazine.split())
    ransom_count = Counter(ransom.split())
    for word, req in ransom_count.items():
        if mag_count[word] < req:
            return False
    return True
