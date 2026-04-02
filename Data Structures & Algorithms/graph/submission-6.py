class Graph:
    
    def __init__(self):
        self.map = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.map:
            self.map[src] = set()
        if dst not in self.map:
            self.map[dst] = set()
        self.map[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.map or dst not in self.map:
            return False
        if dst in self.map[src]:
            self.map[src].remove(dst)
            return True
        return False


    def hasPath(self, src: int, dst: int) -> bool:
        def dfs(node, dest, visit):
            if node == dst:
                return True
            visit.add(node)
            for neighbor in self.map[node]:
                if neighbor not in visit:
                    if dfs(neighbor, dest, visit):
                        return True
            return False
        return dfs(src, dst, set())


