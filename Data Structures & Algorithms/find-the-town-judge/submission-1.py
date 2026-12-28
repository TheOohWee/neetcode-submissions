class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        score = {i: 0 for i in range(1, n + 1)}
        
        for a, b in trust:
            # trust someone
            score[a] -= 1
            # someone trusts
            score[b] += 1
        
        for i in score:
            if score[i] == n - 1:
                return i
        
        return - 1