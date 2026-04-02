# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSortHelper(self, s, e, arr):
        if ((e - s) + 1) <= 1:
            return arr
        
        pivot = e
        insertPos = s
        
        i = s

        while i < pivot:
            if arr[i].key < arr[pivot].key:
                arr[i], arr[insertPos] = arr[insertPos], arr[i]
                insertPos += 1
            i += 1
        
        arr[insertPos], arr[pivot] = arr[pivot], arr[insertPos]

        self.quickSortHelper(s, insertPos - 1, arr)
        self.quickSortHelper(insertPos + 1, e, arr)

        return arr

    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.quickSortHelper(0, len(pairs) - 1, pairs)


