class Solution:
    def combinationSum2(self, c: List[int], target: int) -> List[List[int]]:
        res = []
        c.sort()

        def dfs(i, combo, total, visited):
            if total == target:
                res.append(combo[:])
                return 
            if len(c) == i or target < total:  
                return 

            skipped_copy = i > 0 and c[i] == c[i - 1] and (i - 1) not in visited

            if not skipped_copy:
                visited.add(i)
                combo.append(c[i])
                dfs(i + 1, combo, total + c[i], visited)
                combo.pop()
                visited.remove(i)

            dfs(i + 1, combo, total, visited)

        dfs(0, [], 0, set())
        return res