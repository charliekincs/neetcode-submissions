class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        cur_min = cur_max = 1
        for num in nums:
            tmp = num * cur_max
            cur_max = max(num, cur_min * num, tmp)
            cur_min = min(num, cur_min * num, tmp)
            res = max(res, cur_max)

        return res