# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return False
        tortoise = hare = head
        hare = hare.next

        while tortoise and hare:
            if tortoise == hare:
                return True
            
            tortoise = tortoise.next
            hare = hare.next
            if not hare:
                return False
            hare = hare.next
        
        return False
        
