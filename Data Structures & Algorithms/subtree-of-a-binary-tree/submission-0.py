# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root or not subRoot:
            return False
        
        def same(node, other_node):
            if not node and not other_node:
                return True
            if not node or not other_node:
                return False
            if node.val != other_node.val:
                return False
            return same(node.left, other_node.left) and same(node.right, other_node.right)
        
        if root and subRoot and root.val == subRoot.val and same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
