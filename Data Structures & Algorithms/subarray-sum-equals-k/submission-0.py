class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = cur_sum = 0
        prefix = {0 : 1}

        for num in nums:
            cur_sum += num
            diff = cur_sum - k

            res += prefix.get(diff, 0)
            prefix[cur_sum] = 1 + prefix.get(cur_sum, 0)

        return res

