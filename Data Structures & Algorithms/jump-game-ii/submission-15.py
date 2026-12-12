class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        l, r = 0, 0
        res = 0
        while l <= r and r < n:
            for l in range(r + 1):
                if nums[l] == 0:
                    l += 1
                    continue
                jump = nums[l] + l
                if jump >= n - 1:
                    return res + 1
                if jump > r:
                    r = jump
            res += 1

        return res
