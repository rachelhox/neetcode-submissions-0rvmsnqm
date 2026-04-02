class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0 for _ in range(capacity)]
        self.size = 0
        self.cap = capacity

    def get(self, i: int) -> int:
        return self.array[i]


    def set(self, i: int, n: int) -> None:
        # if self.size + 1 > self.cap:
        #     # resize array to double the self.capacity
        #     self.resize()
        # for j in range(i + 1, self.size + 1):
        #     self.array[j] = self.array[j-1]
        self.array[i] = n
        # self.size += 1


    def pushback(self, n: int) -> None:
        if self.size + 1 > self.cap:
            # resize array to double the self.capacity
            self.resize()
        self.array[self.size] = n
        self.size += 1



    def popback(self) -> int:
        print('arr', self.array)
        val = self.array[self.size - 1]
        self.array[self.size - 1] = 0
        self.size -= 1
        return val
 

    def resize(self) -> None:
        for _ in range(self.cap):
            self.array.append(0)
        self.cap *= 2
        

    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return self.cap
