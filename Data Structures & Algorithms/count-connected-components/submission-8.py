class Solution:

    parent = defaultdict(int)
    size = defaultdict(int)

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


    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.parent = defaultdict(int)
        self.size = defaultdict(int)
        for i in range(n):
            self.parent[i] = i
            self.size[i] = 1
        
        components = n
        for u, v in edges:
            if self.union(u, v):
                components -= 1
        
        return components
