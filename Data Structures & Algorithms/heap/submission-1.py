class MinHeap:
    
    def __init__(self):
        self.heap = [0]
        
    def isEmpty(self):
        if len(self.heap) == 1:
            return True
        return False

    def push(self, val: int) -> None:
        self.heap.append(val)
        i = len(self.heap) - 1
        self._bubble_up(i)


    def pop(self) -> int:
        if self.isEmpty():
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        
        res = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        return res
        
    def _bubble_up(self, i):
        while i > 1 and self.heap[i] < self.heap[i // 2]:
            tmp = self.heap[i]
            self.heap[i] = self.heap[i // 2]
            self.heap[i // 2] = tmp
            i = i // 2
    
    def _bubble_down(self, i):
        # if the new swapped el has => one child (has left child)
        while (i*2) < len(self.heap):
            if i*2+1 < len(self.heap) and self.heap[i*2+1] < self.heap[i*2] and self.heap[i] > self.heap[i*2+1]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[i*2+1]
                self.heap[i*2+1] = tmp
                i = i*2+1
            elif self.heap[i*2] < self.heap[i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[i*2]
                self.heap[i*2] = tmp
                i = i*2
            else:
                break


    def top(self) -> int:
        if self.isEmpty():
            return -1
        return self.heap[1]
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums

        i = (len(self.heap) - 1) // 2
        while i > 0:
            self._bubble_down(i)
            i -= 1

        
        