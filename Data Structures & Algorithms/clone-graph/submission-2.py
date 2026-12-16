"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        created = {node.val : Node(node.val)}
        
        q = deque([node])
        while q:
            cur = q.popleft()
            for nei in cur.neighbors:
                if nei.val in created:
                    created[cur.val].neighbors.append(created[nei.val])
                    continue
                new = Node(nei.val)
                created[nei.val] = new
                created[cur.val].neighbors.append(new)
                q.append(nei)
        return created[1]
