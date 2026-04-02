class TreeNode:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

class TreeMap:
    
    def __init__(self):
        self.root = None


    def insert(self, key: int, val: int) -> None:
        newNode = TreeNode(key, val)
        if not self.root:
            self.root = newNode
            return
        curr = self.root
        while True:
            if key < curr.key:
                if curr.left == None:
                    curr.left = newNode
                    return
                curr = curr.left
            elif key > curr.key:
                if curr.right == None:
                    curr.right = newNode
                    return
                curr = curr.right
            else:
                curr.val = val 
                return
        


    def get(self, key: int) -> int:
        if not self.root:
            return -1
        curr = self.root
        while curr:
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return curr.val
        return -1
        


    def getMin(self) -> int:
        if not self.root:
            return -1
        curr = self.root
        while curr and curr.left:
            curr = curr.left
        return curr.val


    def getMax(self) -> int:
        if not self.root:
            return -1
        curr = self.root
        while curr and curr.right:
            curr = curr.right
        return curr.val
    
    def findMin(self, node: TreeNode):
        curr = node
        while curr and curr.left:
            curr = curr.left
        return curr

    def removeHelper(self, node: TreeNode, key: int):
        if not node:
            return None
        curr = node
        if key < curr.key:
            curr.left = self.removeHelper(curr.left, key)
        elif key > curr.key:
            curr.right = self.removeHelper(curr.right, key)
        else:
            if not curr.left:
                return curr.right
            if not curr.right:
                return curr.left
            else:
                minNode = self.findMin(curr.right)
                curr.key = minNode.key
                curr.val = minNode.val
                curr.right = self.removeHelper(curr.right, minNode.key)
            return curr



    def remove(self, key: int) -> None:
        self.root = self.removeHelper(self.root, key)
        

    def inorderTraversal(self, node: TreeNode, arr: List[int]):
        if not node:
            return
        self.inorderTraversal(node.left, arr)
        arr.append(node.key)
        self.inorderTraversal(node.right, arr)

    def getInorderKeys(self) -> List[int]:
        array = []
        self.inorderTraversal(self.root, array)
        return array


