class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = set()
        def dfs(node, parent):
            if node in visited:
                return
            
            visited.add(node)
            for nei in adj[node]:
                if nei == parent:
                    continue
                dfs(nei, node)
        
        components = 0
        for node in range(n):
            if node not in visited:
                dfs(node, node)
                components += 1
        
        return components
