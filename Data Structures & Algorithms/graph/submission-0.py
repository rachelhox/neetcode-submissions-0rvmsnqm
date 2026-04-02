class Graph:
    
    def __init__(self):
        self.adjList = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = set()
        if dst not in self.adjList:
            self.adjList[dst] = set()
        self.adjList[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adjList or dst not in self.adjList:
            return False
        self.adjList[src].remove(dst)
        return True
        

    def hasPath(self, src: int, dst: int) -> bool:
        def dfs(node, visit):
            if node == dst:
                return True
            
            if node in visit:
                return False
            
            visit.add(node)
            for neighbor in self.adjList[node]:
                if dfs(neighbor, visit):
                    return True
            return False
        return dfs(src, set())
        



