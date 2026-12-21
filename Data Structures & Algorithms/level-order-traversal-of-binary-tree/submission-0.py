# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
            
        result = []
        frontier = deque() 
        frontier.append(root)
        l = len(frontier)
        level = []

        while frontier:
            if len(level) == 0:
                l = len(frontier)
            node = frontier.popleft()
            level.append(node.val)
            if node.left:
                frontier.append(node.left)
            if node.right:
                frontier.append(node.right)
            if len(level) == l:
                result.append(level) 
                level = []


        return result