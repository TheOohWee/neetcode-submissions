"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        d = defaultdict(Node)

        def dfs(node): 
            a = Node()
            if node in d:
                return d[node]
            d[node] = a 
            a.val = node.val
            for n in node.neighbors: 
                
                a.neighbors.append(dfs(n))
                

            return a


        return dfs(node) if node else None
            