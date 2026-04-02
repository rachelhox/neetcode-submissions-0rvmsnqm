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
        q = deque()
        visit = set()
        q.append(src)
        visit.add(src)

        while len(q) > 0:
            for i in range(len(q)):
                node = q.popleft()
                if node == dst:
                    return True
                for neighbor in self.map.get(node, []):
                    if neighbor not in visit:
                        q.append(neighbor)
                        visit.add(neighbor)
        return False


