class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        indegrees = [0] * numCourses
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegrees[course] += 1
        
        ordering = []
        visited = set()
        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            ordering.append(node)
            for nei in adj[node]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    dfs(nei)
        

        for node in range(numCourses):
            if node not in visited and indegrees[node] == 0:
                dfs(node)
        return ordering if len(ordering) == numCourses else []
