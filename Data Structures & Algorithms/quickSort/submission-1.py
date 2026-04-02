# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.quickSortHelper(0, len(pairs) - 1, pairs)
    
    def quickSortHelper(self, s, e, arr):
        if (e - s) + 1 <= 1:
            return arr
        
        l = s
        i = s
        while i < e:
            if arr[i].key < arr[e].key:
                tmp = arr[i]
                arr[i] = arr[l]
                arr[l] = tmp
                l += 1
            i += 1

        temp = arr[l]
        arr[l] = arr[e]
        arr[e] = temp

        pivot = l

        self.quickSortHelper(s, pivot - 1, arr)
        self.quickSortHelper(pivot + 1, e, arr)

        return arr

        