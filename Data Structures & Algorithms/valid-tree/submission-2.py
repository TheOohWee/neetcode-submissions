class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 1. everything is connected 
        # 2. no cycles
        if not n:
            return True

        neighbors = defaultdict(list)
        visited = set()

        for a, b in edges: 
            neighbors[a].append(b)
            neighbors[b].append(a)

        def dfs(node, prev):
            if node in visited:
                return False

            visited.add(node)
            
            for nxt in neighbors[node]:
                if nxt == prev:
                    continue 
                if not dfs(nxt, node):
                    return False

            return True

        return dfs(0, -1) and n == len(visited)
            