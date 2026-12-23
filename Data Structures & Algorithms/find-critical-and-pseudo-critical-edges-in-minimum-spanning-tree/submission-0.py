class Solution:

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu == pv:
            return False
        
        if self.size[pu] > self.size[pv]:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]
        else:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]
        return True
    
    def kruskal(self, n, edges, skip=-1, force=-1):
        self.parent = list(range(n))
        self.size = [1] * n
        weight = 0
        mst = set()
        if force != -1:
            w, u, v, i = next(edge for edge in edges if edge[3] == force)
            weight += w
            self.union(u, v)
            mst.add((u, v))
        for w, u, v, i in edges:
            if i == skip:
                continue
            if self.union(u, v):
                weight += w
                mst.add((u, v))

        return weight if len(mst) == n - 1 else float('inf')


    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        edges = [(w, u, v, i) for i, (u, v, w) in enumerate(edges)]
        edges.sort()

        W = self.kruskal(n, edges)
        critical = []
        psuedo = []
        for w, u, v, i in edges:
            if self.kruskal(n, edges, skip=i) > W:
                critical.append(i)
            elif self.kruskal(n, edges, force=i) == W:
                psuedo.append(i) 

        return [critical, psuedo]
