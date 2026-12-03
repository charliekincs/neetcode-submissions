# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from functools import cache

class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        @cache
        def dp(node):
            if not node:
                return 0

            node_plus_grandchildren = node.val
            if node.left:
                node_plus_grandchildren += dp(node.left.left) + dp(node.left.right)
            if node.right:
                node_plus_grandchildren += dp(node.right.right) + dp(node.right.left)
            
            children_sum = dp(node.left) + dp(node.right)
            return max(node_plus_grandchildren, children_sum)

        return dp(root)
            

