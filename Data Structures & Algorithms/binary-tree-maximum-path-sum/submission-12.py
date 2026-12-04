# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from functools import cache
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        best = float('-inf')
        @cache
        def dp(node):
            nonlocal best
            if not node:
                return 0
            
            if (left := dp(node.left)) < 0:
                left = 0      
            if (right := dp(node.right)) < 0:
                right = 0
            best = max(best, node.val + left + right)
            return max(node.val + left, node.val + right)

        dp(root)
        return best
        