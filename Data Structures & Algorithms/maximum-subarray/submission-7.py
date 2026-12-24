class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = float('-inf')
        cur_sum = float('-inf')
        for num in nums:
            if num > num + cur_sum:
                cur_sum = num
            else:
                cur_sum += num
            res = max(res, cur_sum)
        return res