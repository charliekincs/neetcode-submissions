# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            cur = cur.next
            length += 1
        
        if length == 1 and n == 1:
            return None
        if length == n:
            return head.next
        
        cur = head
        pos = 1
        while pos != length - n:
            cur = cur.next
            pos += 1
        
        if cur.next:
            cur.next = cur.next.next
        return head