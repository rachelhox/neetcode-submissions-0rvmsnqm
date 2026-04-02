class Node:

    def __init__(self, val, prev=None, nxt=None):
        self.val = val
        self.prev = prev
        self.next = nxt

class Deque:
    
    def __init__(self):
        self.left, self.right = Node(-1), Node(-1)
        self.left.next, self.right.prev = self.right, self.left


    def isEmpty(self) -> bool:
        return (self.left.next == self.right and self.right.prev == self.left)
        

    def append(self, value: int) -> None:
        new = Node(value)
        prev = self.right.prev
        prev.next = new
        new.prev = prev
        new.next = self.right
        self.right.prev = new
        
        

    def appendleft(self, value: int) -> None:
        new = Node(value)
        nxt = self.left.next
        self.left.next = new
        new.prev = self.left
        new.next = nxt
        nxt.prev = new
        

    def pop(self) -> int:
        if self.right.prev == self.left:
            return -1
        removal = self.right.prev
        prev = removal.prev
        prev.next = removal.next
        self.right.prev = prev
        return removal.val
        

    def popleft(self) -> int:
        if self.left.next == self.right:
            return -1
        removal = self.left.next
        nxt = removal.next
        self.left.next = nxt
        nxt.prev = self.left
        return removal.val
        
