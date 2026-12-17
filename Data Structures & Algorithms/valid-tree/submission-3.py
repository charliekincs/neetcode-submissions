class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # no cycles
        # connected
        adj = defaultdict(list)
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            for nei in adj[node]:
                if nei == parent:
                    continue
                if not dfs(nei, node):
                    return False
            return True
        
        visited = set()
        for node in range(n):
            if visited:
                if node in visited:
                    continue
                return False
            if not dfs(node, node):
                return False
        
        return True