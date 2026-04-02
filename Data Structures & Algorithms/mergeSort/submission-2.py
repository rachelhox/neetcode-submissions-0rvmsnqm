# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:

        return self.subMs(0, len(pairs) - 1, pairs)

    def subMs(self, s, e, ps):
        if e < s:
            return []

        if (e - s + 1) <= 1:
            return [ps[s]]

        m = s + ((e-s) // 2)

        left = self.subMs(s, m, ps)
        right = self.subMs(m+1, e, ps)

        return self.merge(left, right)
    
    def merge(self, l: List[Pair], r: List[Pair]):
        L, R = 0, 0
        res = []

        while L < len(l) and R < len(r):
            if l[L].key <= r[R].key:
                res.append(l[L])
                L += 1
            else:
                res.append(r[R])
                R += 1
        
        while L < len(l):
            res.append(l[L])
            L += 1
        
        while R < len(r):
            res.append(r[R])
            R += 1
        
        return res

