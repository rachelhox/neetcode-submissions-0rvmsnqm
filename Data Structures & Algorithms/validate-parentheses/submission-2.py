class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {')': '(', '}': '{', ']': '['}
        stack = []

        for c in s:
            if c in closeToOpen:
                if not stack:
                    return False
                else:
                    o = stack.pop()
                    if closeToOpen[c] != o:
                        return False
            else:
                stack.append(c)
        return True if not stack else False
        