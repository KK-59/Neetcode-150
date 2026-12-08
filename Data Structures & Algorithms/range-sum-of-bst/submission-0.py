# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        def fun(root):
            if root == None:
                return 0
            if root.val <= high and root.val >= low: 
                return root.val  + fun(root.left) + fun(root.right)
            elif root.val < low: 
                return fun(root.right)
            elif root.val > high:
                return fun(root.left)
            else:
                return 0
        return fun(root)

            