# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        pos = 1
        cur = left_prev = head
        while cur and pos != left:
            left_prev = cur
            cur = cur.next
            pos += 1
        
        prev = None
        end = cur
        while pos != right + 1:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
            pos += 1
        end.next = nxt

        if left != 1:
            left_prev.next = prev

        return prev if left == 1 else head