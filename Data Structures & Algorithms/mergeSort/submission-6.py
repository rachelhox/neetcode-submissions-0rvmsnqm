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
            return arr
        
        m = (s + e) // 2
        self.mergeSortHelper(s, m, arr)
        self.mergeSortHelper(m+1, e, arr)

        self.merge(s, m, e, arr)

        return arr
    
    def merge(self, s, m, e, arr):
        L = arr[s:m+1]
        R = arr[m+1:e+1]
        i = s
        j = 0
        k = 0

        while j < len(L) and k < len(R):
            if L[j].key <= R[k].key:
                arr[i] = L[j]
                j += 1
            else:
                arr[i] = R[k]
                k += 1
            i += 1
        
        while j < len(L):
            arr[i] = L[j]
            j += 1
            i += 1
        
        while k < len(R):
            arr[i] = R[k]
            k += 1
            i += 1
        return arr

