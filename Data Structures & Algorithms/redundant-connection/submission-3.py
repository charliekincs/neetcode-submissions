class Solution:

    PARENT = defaultdict(int)
    SIZE = defaultdict(int)

    def find(self, u):
        if self.PARENT[u] != u:
            self.PARENT[u] = self.find(self.PARENT[u])
        return self.PARENT[u]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False

        if self.SIZE[pu] > self.SIZE[pv]:
            self.PARENT[pv] = pu
            self.SIZE[pu] += self.SIZE[pv]
        else:
            self.PARENT[pu] = pv
            self.SIZE[pv] += self.SIZE[pu]
        return True
        

    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        for v1, v2 in edges:
            self.PARENT[v1] = v1
            self.SIZE[v1] = 1
            self.PARENT[v2] = v2
            self.SIZE[v2] = 1
        
        redundant = []
        for v1, v2 in edges:
            if not self.union(v1, v2):
                redundant.append([v1, v2])
        
        return redundant[-1]
