class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        
        visited = set()
        def dfs(parent, node):
            if node in visited:
                return
            
            visited.add(node)
            for nei in adj[node]:
                if nei == parent:
                    continue
                dfs(node, nei)
        
        components = 0
        for node in range(n):
            if node not in visited:
                dfs(node, node)
                components += 1
            
        return components
