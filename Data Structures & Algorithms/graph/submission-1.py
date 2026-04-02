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
        if src in self.adjList:
            if dst in self.adjList[src]:
                self.adjList[src].remove(dst)
                return True
        return False


    def hasPath(self, src: int, dst: int) -> bool:
        if src not in self.adjList:
            return False
        if src == dst:
            return True
        
        for neighbor in self.adjList[src]:
            if self.hasPath(neighbor, dst):
                return True
        return False

