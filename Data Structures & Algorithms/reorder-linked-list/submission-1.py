# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        while fast:
            if fast:
                fast = fast.next
            if fast:
                fast = fast.next
            slow = slow.next
        
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        slow = prev

        cur = head
        while cur:
            nxt = cur.next
            cur.next = slow
            if slow:
                slow = slow.next
            if cur.next:
                cur.next.next = nxt
                cur = cur.next.next
            else:
                cur = cur.next

