# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        key = root.val

        def dfs(node, key):
            if not node:
                return

            if node.val >= key:
                self.count += 1
                key = node.val

            dfs(node.left, key)
            dfs(node.right, key)

        dfs(root, key)
        return self.count