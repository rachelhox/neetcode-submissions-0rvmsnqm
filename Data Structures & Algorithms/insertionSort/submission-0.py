# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        res = []

        for i in range(0, len(pairs)):
            j = i - 1
            if j < 0:
                res.append(pairs[:])
                continue
            while pairs[j].key > pairs[j+1].key and j >= 0:
                tmp = pairs[j + 1]
                pairs[j + 1] = pairs[j]
                pairs[j] = tmp
                j -= 1
            res.append(pairs[:])
        return res

        