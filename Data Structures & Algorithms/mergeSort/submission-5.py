# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        self.mergeSortHelper(0, len(pairs) - 1, pairs)
        return pairs
    
    def mergeSortHelper(self, s, e, arr):
        if (e - s + 1) <= 1:
            return
        
        m = s + (e - s) // 2
        
        self.mergeSortHelper(s, m, arr)
        self.mergeSortHelper(m + 1, e, arr)

        self.merge(s, m, e, arr)
    
    def merge(self, start, mid, end, array):
        L = array[start:mid+1]
        R = array[mid+1:end+1]
        i = start
        l, r = 0, 0

        while l < len(L) and r < len(R):
            if L[l].key <= R[r].key:
                array[i] = L[l]
                l += 1
            else:
                array[i] = R[r]
                r += 1
            i += 1
        
        while l < len(L):
            array[i] = L[l]
            l += 1
            i += 1
        
        while r < len(R):
            array[i] = R[r]
            r += 1
            i += 1  
               

