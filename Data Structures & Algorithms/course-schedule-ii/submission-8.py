class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        indegrees = [0] * numCourses
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegrees[course] += 1
        
        q = deque([node for node in range(numCourses) if indegrees[node] == 0])
        ordering = []
        while q:
            cur = q.popleft()
            for nei in adj[cur]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)
            ordering.append(cur)

        return ordering if len(ordering) == numCourses else []