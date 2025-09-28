TOMBSTONE = object()

class LinearProbingHashTable:
    def __init__(self, capacity=11):
        self.capacity = capacity
        self.size = 0
        self.keys = [None] * capacity
        self.values = [None] * capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def _find_slot(self, key):
        idx = self._hash(key)
        first_tombstone = None
        for i in range(self.capacity):
            j = (idx + i) % self.capacity
            k = self.keys[j]
            if k is None:
                return (first_tombstone or j, False)
            if k is TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = j
            elif k == key:
                return (j, True)
        return (first_tombstone or -1, False)

    def insert(self, key, value):
        slot, found = self._find_slot(key)
        if slot == -1:
            raise RuntimeError("HashTable full")
        if found:
            self.values[slot] = value
        else:
            self.keys[slot] = key
            self.values[slot] = value
            self.size += 1
            if self.size / self.capacity > 0.7:
                self._resize(self.capacity * 2 + 1)

    def search(self, key):
        slot, found = self._find_slot(key)
        if found:
            return self.values[slot]
        return None

    def delete(self, key):
        slot, found = self._find_slot(key)
        if found:
            self.keys[slot] = TOMBSTONE
            self.values[slot] = None
            self.size -= 1
            return True
        return False

    def _resize(self, new_capacity):
        old_items = [(k, v) for k, v in zip(self.keys, self.values) if k is not None and k is not TOMBSTONE]
        self.capacity = new_capacity
        self.keys = [None] * new_capacity
        self.values = [None] * new_capacity
        self.size = 0
        for k, v in old_items:
            self.insert(k, v)
