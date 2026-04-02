class ListNode:

    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    
    def get(self, index: int) -> int:
        cur = self.head
        i = 0
        while cur:
            if i == index:
                return cur.next.val if cur.next else -1
            cur = cur.next
            i += 1
        return -1
        

    def insertHead(self, val: int) -> None:
        nxt = self.head.next
        new = ListNode(val)
        self.head.next = new
        new.next = nxt
        while self.tail and self.tail.next:
            self.tail = self.tail.next

        

    def insertTail(self, val: int) -> None:
        new = ListNode(val)
        cur = self.head
        while cur and cur.next:
            cur = cur.next
        cur.next = new
        cur = cur.next
        self.tail = cur

        

    def remove(self, index: int) -> bool:
        i = 0
        cur = self.head
        while cur:
            if i == index:
                if cur.next:
                    cur.next = cur.next.next
                    return True
                else:
                    return False
            cur = cur.next
            i += 1
        return False
        

    def getValues(self) -> List[int]:
        arr = []
        cur = self.head.next
        while cur:
            arr.append(cur.val)
            cur = cur.next
        return arr
        
