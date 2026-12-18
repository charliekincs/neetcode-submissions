"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        created = {}
        cur = head
        new = Node(5)
        while cur:
            new.next = Node(cur.val)
            created[cur] = new.next
            cur = cur.next
            new = new.next
        
        cur = head
        while cur:
            if cur.random:
                created[cur].random = created[cur.random]
            cur = cur.next
        
        return created[head]
