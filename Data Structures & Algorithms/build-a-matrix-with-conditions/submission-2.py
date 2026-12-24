class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        r_adj = defaultdict(list)
        r_indegrees = [0] * k
        for above, below in rowConditions:
            r_adj[above - 1].append(below - 1)
            r_indegrees[below - 1] += 1
        
        c_adj = defaultdict(list)
        c_indegrees = [0] * k
        for left, right in colConditions:
            c_adj[left - 1].append(right - 1)
            c_indegrees[right - 1] += 1
        
        def topo(adj, indegrees):
            q = deque([i for i in range(k) if indegrees[i] == 0])

            order = []
            while q:
                cur = q.popleft()
                order.append(cur)
                for nei in adj[cur]:
                    indegrees[nei] -= 1
                    if indegrees[nei] == 0:
                        q.append(nei)
            return order if len(order) == k else []
        
        r_order = topo(r_adj, r_indegrees)
        c_order = topo(c_adj, c_indegrees)
        if r_order == [] or c_order == []:
            return []

        res = [[0 for _ in range(k)] for _ in range(k)]
        for i in range(k):
            for j in range(k):
                if r_order[i] == c_order[j]:
                    res[i][j] = r_order[i] + 1
        
        return res