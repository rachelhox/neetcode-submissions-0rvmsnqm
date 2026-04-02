class ListNode:

    def __init__(self, key, val, nxt):
        self.key = key
        self.val = val
        self.nxt = None

class HashTable:
    
    def __init__(self, capacity: int):
        self.array = []
        for _ in range(capacity):
            self.array.append(ListNode(-1, -1, None))
        self.capacity = capacity
        self.size = 0


    def insert(self, key: int, value: int) -> None:
        if ((self.size + 1) / self.capacity) >= 0.5:
            self.resize()
        idx = key % self.capacity
        curr = self.array[idx]
        while curr.nxt != None:
            if curr.nxt.key == key:
                break
            curr = curr.nxt
        following = curr.nxt
        curr.nxt = ListNode(key, value, following)
        self.size += 1


    def get(self, key: int) -> int:
        idx = key % self.capacity
        curr = self.array[idx]
        while curr and curr.key != key:
            curr = curr.nxt
        return -1 if not curr else curr.val


    def remove(self, key: int) -> bool:
        idx = key % self.capacity
        prev, curr = self.array[idx], self.array[idx].nxt
        while prev and prev.nxt:
            if prev.nxt.key == key:
                prev.nxt = prev.nxt.nxt
                self.size -= 1
                return True
            prev = prev.nxt
        return False



    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity


    def resize(self) -> None:
        for _ in range(self.capacity):
            self.array.append(ListNode(-1, -1, None))
        self.capacity *= 2

