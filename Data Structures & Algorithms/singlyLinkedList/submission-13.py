class ListNode:

    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    
    def get(self, index: int) -> int:
        cur = self.head.next
        i = 0
        while cur:
            if i == index:
                return cur.val
            cur = cur.next
            i += 1
        return -1
        

    def insertHead(self, val: int) -> None:
        nxt = self.head.next
        new = ListNode(val)
        self.head.next = new
        new.next = nxt
        # if list was empty before insertHead
        if not new.next:
            self.tail = new

        

    def insertTail(self, val: int) -> None:
        new = ListNode(val)
        self.tail.next = new
        self.tail = self.tail.next

        

    def remove(self, index: int) -> bool:
        i = 0
        cur = self.head
        while i < index and cur:
            cur = cur.next
            i += 1
        
        # Remove the node ahead of cur
        if cur and cur.next:
            # if removal node is tail node
            if cur.next == self.tail:
                self.tail = cur
            cur.next = cur.next.next
            return True
        return False
        

    def getValues(self) -> List[int]:
        arr = []
        cur = self.head.next
        while cur:
            arr.append(cur.val)
            cur = cur.next
        return arr
        
