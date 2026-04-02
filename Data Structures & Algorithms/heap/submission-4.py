class MinHeap:
    
    def __init__(self):
        self.heap = [0]
        

    def push(self, val: int) -> None:
        self.heap.append(val)
        i = len(self.heap) - 1
        while (i // 2) > 0:
            if self.heap[i] < self.heap[i // 2]:
                self.heap[i], self.heap[i // 2] = self.heap[i // 2], self.heap[i]
            i = i // 2
    
    def bubble_down(self, i):
        while i < len(self.heap):
            if (i*2+1) < len(self.heap) and self.heap[i*2+1] < self.heap[i*2] and self.heap[i*2+1] < self.heap[i]:
                tmp = self.heap[i*2+1]
                self.heap[i*2+1] = self.heap[i]
                self.heap[i] = tmp
                i = i*2+1
            elif i*2 < len(self.heap) and self.heap[i*2] < self.heap[i]:
                tmp = self.heap[i*2]
                self.heap[i*2] = self.heap[i]
                self.heap[i] = tmp
                i = i*2
            else:
                break



    def pop(self) -> int:
        if len(self.heap) == 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        res = self.heap[1]
        self.heap[1] = self.heap.pop()
        self.bubble_down(1)
        return res
        

    def top(self) -> int:
        if len(self.heap) == 1:
            return -1
        return self.heap[1]
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums
        for i in range(len(self.heap) - 1, 0, -1):
            self.bubble_down(i)

        
        