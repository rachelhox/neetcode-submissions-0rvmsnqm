class MinHeap:
    
    def __init__(self):
        self.heap = [0]
        

    def push(self, val: int) -> None:
        self.heap.append(val)
        if len(self.heap) > 2:
            self.bubble_up(len(self.heap) - 1)
        print('heap', self.heap)


    def pop(self) -> int:
        if len(self.heap) <= 1:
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
        nums = [0] + nums
        mid = len(nums) // 2
        self.heap = nums
        for i in range(mid + 1, 0, -1):
            self.bubble_down(i)

    def bubble_up(self, idx):
        while (idx // 2) > 0 and self.heap[idx] < self.heap[idx // 2]:
            self.heap[idx // 2], self.heap[idx] = self.heap[idx], self.heap[idx // 2]
            idx = idx // 2
    
    def bubble_down(self, idx):
        while idx < len(self.heap):
            # swap right child
            if idx * 2 + 1 < len(self.heap) and self.heap[idx * 2 + 1] < self.heap[idx * 2] and self.heap[idx] > self.heap[idx * 2 + 1]:
                self.heap[idx * 2 + 1], self.heap[idx] = self.heap[idx], self.heap[idx * 2 + 1]
                idx = idx * 2 + 1
            # swap left child
            elif idx * 2 < len(self.heap) and self.heap[idx] > self.heap[idx * 2]:
                self.heap[idx * 2], self.heap[idx] = self.heap[idx], self.heap[idx * 2]
                idx = idx * 2
            else:
                break


        
        