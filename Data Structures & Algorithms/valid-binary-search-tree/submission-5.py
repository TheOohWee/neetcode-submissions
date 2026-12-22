# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.bst = True
        key = root.val
        
        def dfs(node, low, high):
            if not node:
                return True
            
            if node.val >= high or node.val <= low: 
                self.bst = False

            dfs(node.left, low, node.val)
            dfs(node.right, node.val, high)

        dfs(root, float('-inf'), float('inf'))
        return self.bst