class ListNode:

    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None


    
    def get(self, index: int) -> int:
        i = 0
        cur = self.head

        while cur:
            if i == index:
                return cur.val
            cur = cur.next
            i += 1
        return -1



        

    def insertHead(self, val: int) -> None:
        cur = ListNode(val)
        nxt = self.head
        cur.next = nxt
        self.head = cur
        
        

    def insertTail(self, val: int) -> None:
        cur = ListNode(val)
        tail = self.head
        while tail and tail.next:
            tail = tail.next
        # edge case: if insertTail is called first,
        # self.head is None
        if tail:
            tail.next = cur
        else:
            self.head = cur
        
        

    def remove(self, index: int) -> bool:
        i = 0
        prev = None
        cur = self.head
        while cur:
            # edge case: index is 0
            if index == 0:
                self.head = self.head.next
                return True
            if i == index:
                prev.next = prev.next.next
                return True
            prev = cur
            cur = cur.next
            i += 1
        return False

        

    def getValues(self) -> List[int]:
        arr = []
        cur = self.head
        while cur:
            arr.append(cur.val)
            cur = cur.next
        return arr
        
