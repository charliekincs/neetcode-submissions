# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inorder_idxs = {}
        for idx, node in enumerate(inorder):
            inorder_idxs[node] = idx

        preorder_idx = 0

        def build(l, r):
            nonlocal preorder_idx
            if l > r:
                return None
            
            inorder_idx = inorder_idxs[preorder[preorder_idx]]
            node = TreeNode(inorder[inorder_idx])
            preorder_idx += 1
            node.left = build(l, inorder_idx - 1)
            node.right = build(inorder_idx + 1, r)
            return node
        
        return build(0, len(inorder) - 1)
            

