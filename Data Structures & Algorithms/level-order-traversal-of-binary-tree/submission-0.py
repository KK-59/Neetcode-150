# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
        q = [root]
        res = []
        while len(q) > 0: 
            temp = []
            for i in range(len(q)): 
                x = q[i]
                if x != None: 
                    temp.append(x.val)
                    if x.left != None:
                        q.append(x.left)
                    if x.right != None:
                        q.append(x.right)
            q = q[i+1:]
            res.append(temp)
        return res
                