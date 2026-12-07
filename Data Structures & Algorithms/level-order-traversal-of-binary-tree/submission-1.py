# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        depth = 0
        def dfs(root, depth): 
            if root == None: 
                return 
            if depth >= len(res): 
                res.append([root.val])
            else:
                res[depth].append(root.val)
            if root.left != None:
                dfs(root.left, depth + 1)
            if root.right != None:
                dfs(root.right, depth + 1)
        dfs(root,depth)
        return res

                