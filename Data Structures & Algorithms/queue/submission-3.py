class Node:

    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class Deque:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.right = self.tail
        self.tail.left = self.head


    def isEmpty(self) -> bool:
        if self.head.right == self.tail:
            return True
        return False
        

    def append(self, value: int) -> None:
        newNode = Node(value)
        prev = self.tail.left
        self.tail.left = newNode
        prev.right = newNode
        newNode.left = prev
        newNode.right = self.tail

        

    def appendleft(self, value: int) -> None:
        newNode = Node(value)
        nxt = self.head.right
        self.head.right = newNode
        nxt.left = newNode
        newNode.right = nxt
        newNode.left = self.head
        

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        delNode = self.tail.left
        prev = delNode.left
        prev.right = self.tail
        self.tail.left = prev
        return delNode.val
        

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        delNode = self.head.right
        nxt = delNode.right
        self.head.right = nxt
        nxt.left = self.head
        return delNode.val
        
