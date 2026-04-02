class MinHeap:
    
    def __init__(self):
        self.heap = []
        

    def push(self, val: int) -> None:
        self.heap.append(val)
        idx = len(self.heap) - 1
        self.bubble_up(idx)


    def pop(self) -> int:
        if self.is_empty():
            return -1
        if len(self.heap) == 1:
            return self.heap.pop()
        res = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.bubble_down(0)
        return res
        

    def top(self) -> int:
        if self.is_empty():
            return -1
        return self.heap[0]

    def is_empty(self):
        return not self.heap    

    # correct approach: bubble down from midway (non-leaf nodes) to heap[0] (root node)
    def heapify(self, nums: List[int]) -> None:
        mid = len(nums) // 2
        self.heap = nums
        for i in range(mid, -1, -1):
            self.bubble_down(i)
        print('check', self.heap)
    
    def bubble_down(self, idx):
        while idx < len(self.heap):
            left = idx * 2 + 1
            right = idx * 2 + 2
            if right < len(self.heap) and self.heap[right] < self.heap[left] and self.heap[idx] > self.heap[right]:
                self.heap[idx], self.heap[right] = self.heap[right], self.heap[idx]
                idx = right
            elif left < len(self.heap) and self.heap[idx] > self.heap[left]:
                self.heap[idx], self.heap[left] = self.heap[left], self.heap[idx]
                idx = left
            else:
                break
    
    def bubble_up(self, idx):
        while ((idx - 1) // 2) >= 0:
            if self.heap[idx] < self.heap[(idx - 1) // 2]:
                self.heap[idx], self.heap[(idx - 1) // 2] = self.heap[(idx - 1) // 2], self.heap[idx]
            idx = (idx - 1) // 2
        
        
        