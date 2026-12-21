from sortedcontainers import SortedList

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        sorted_nums = SortedList(nums)
        return sorted_nums[-k]