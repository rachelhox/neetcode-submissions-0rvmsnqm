class Graph:
    
    def __init__(self):
        self.adjList = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = set()
        self.adjList[src].add(dst)
        if dst not in self.adjList:
            self.adjList[dst] = set()


    def removeEdge(self, src: int, dst: int) -> bool:
        if src in self.adjList:
            if dst in self.adjList:
                self.adjList[src].remove(dst)
                return True
        return False


    def hasPath(self, src: int, dst: int) -> bool:
        return self.bfs(src, dst)

    def bfs(self, src, dst):
        if src not in self.adjList:
            return False
        q = deque()
        q.append(src)
        visit = set()
        visit.add(src)

        while q:
            cur = q.popleft()
            if cur == dst:
                return True
            for neighbour in self.adjList[cur]:
                if neighbour not in visit:
                    visit.add(neighbour)
                    q.append(neighbour)
        return False

    def dfs(self, src, dst, visited):
        if not src:
            return False
        if src not in self.adjList:
            return False
        if src == dst:
            return True
        visited.add(src)
        for node in self.adjList[src]:
            if self.dfs(node, dst, visited):
                return True
        return False

