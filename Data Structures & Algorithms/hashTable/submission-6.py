class Node:

    def __init__(self, key, value, nxt):
        self.key = key
        self.value = value
        self.nxt = nxt

class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.array = []
        for _ in range(capacity):
            self.array.append(Node(-1, -1, None))

    def hashing(self, key: int):
        return key % self.capacity

    def insert(self, key: int, value: int) -> None:
        if ((self.size + 1) / self.capacity) >= 0.5:
            self.resize()
        idx = self.hashing(key)
        prev, head = None, self.array[idx]
        while head:
            if head.key == key:
                head.value = value
                return
            prev = head
            head = head.nxt
        node = Node(key, value, None)
        prev.nxt = node
        self.size += 1

    def get(self, key: int) -> int:
        idx = self.hashing(key)
        head = self.array[idx]
        while head:
            if head.key == key:
                return head.value
            head = head.nxt
        return -1

    def remove(self, key: int) -> bool:
        idx = self.hashing(key)
        prev, head = None, self.array[idx]
        while head:
            if head.key == key:
                prev.nxt = head.nxt
                self.size -= 1
                return True
            prev = head
            head = head.nxt
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        # rehash all the keys based on the new capacity
        self.capacity *= 2
        newArr = [Node(-1,-1,None) for _ in range(self.capacity)]
        for i in range(len(self.array)):
            head = self.array[i].nxt
            if head:
                idx = self.hashing(head.key)
                newArr[idx].nxt = head
        self.array = newArr


