# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        newNode = TreeNode(val, None, None)
        if not root:
            return newNode
        curr = root
        while True:
            if val < curr.val:
                if curr.left == None:
                    curr.left = newNode
                    return root
                curr = curr.left
            elif val > curr.val:
                if curr.right == None:
                    curr.right = newNode
                    return root
                curr = curr.right
            


        