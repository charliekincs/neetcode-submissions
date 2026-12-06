class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        l = 0
        for r in range(len(nums)):
            while q and nums[q[0]] < nums[r]:
                q.popleft()
            
            q.appendleft(r)
            while q and q[-1] < l:
                q.pop()
                
            if r >= k - 1:
                res.append(nums[q[-1]])
                l += 1
        
        return res
            