# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []
        for idx, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, idx))
        
        if not min_heap:
            return None

        res = ListNode(5)
        cur = res
        while min_heap:
            val, idx = heapq.heappop(min_heap)
            cur.next = lists[idx]
            cur = cur.next
            lists[idx] = lists[idx].next
            if lists[idx]:
                heapq.heappush(min_heap, (lists[idx].val, idx))
        
        return res.next
