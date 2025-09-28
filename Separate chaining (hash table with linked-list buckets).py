class ChainingHashTable:
    def __init__(self, capacity=11):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def insert(self, key, value):
        b = self.buckets[self._hash(key)]
        for i, (k, v) in enumerate(b):
            if k == key:
                b[i] = (key, value)
                return
        b.append((key, value))
        self.size += 1

    def search(self, key):
        b = self.buckets[self._hash(key)]
        for k, v in b:
            if k == key:
                return v
        return None

    def delete(self, key):
        b = self.buckets[self._hash(key)]
        for i, (k, v) in enumerate(b):
            if k == key:
                b.pop(i)
                self.size -= 1
                return True
        return False
