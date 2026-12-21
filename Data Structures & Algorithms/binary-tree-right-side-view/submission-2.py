# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        frontier = deque() 
        frontier.append(root)
        result = []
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

        
        return [level[-1] for level in result]
