# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def valid(node, highest, lowest):
            if not node:
                return True
            if (lowest != float('inf') and node.val <= lowest) or (highest != float('-inf') and node.val >= highest):
                return False
            
            return valid(node.left, lowest=lowest, highest=node.val) and valid(node.right, highest=highest, lowest=node.val)

        return valid(root, float('-inf'), float('inf'))
                