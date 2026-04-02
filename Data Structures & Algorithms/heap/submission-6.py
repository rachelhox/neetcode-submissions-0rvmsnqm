class MinHeap:
    
    def __init__(self):
        self.heap = [0]
        

    def push(self, val: int) -> None:
        self.heap.append(val)
        i = len(self.heap) - 1
        self._bubble_up(i)


    def pop(self) -> int:
        if len(self.heap) == 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        val = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        return val

        

    def top(self) -> int:
        return self.heap[1] if len(self.heap) > 1 else -1
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums
        for i in reversed(range(1, len(self.heap))):
            self._bubble_down(i)
    
    def _bubble_down(self, i):
        child = i * 2
        while child < len(self.heap):
            if (child + 1) < len(self.heap) and self.heap[child + 1] < self.heap[child]:
                child += 1
            
            if self.heap[i] < self.heap[child]:
                break
            self.heap[i], self.heap[child] = self.heap[child], self.heap[i]
            i = child
            child = i * 2

    
    def _bubble_up(self, i):
        while (i // 2) >= 1:
            if self.heap[i] < self.heap[i // 2]:
                self.heap[i], self.heap[i // 2] = self.heap[i // 2], self.heap[i]
            i = i // 2


        
        