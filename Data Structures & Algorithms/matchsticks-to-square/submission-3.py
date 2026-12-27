class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # total length not divisible by 4 is False: 16 is good for further checks
        s = sum(matchsticks)
        if s % 4 != 0:
            return False

        # store lengths of each side
        sides = [0, 0, 0, 0]
        matchsticks.sort(reverse = True)
        
        # side length is 4
        a = s / 4

        def dfs(i):
            # start at the bigger stick 
            if len(matchsticks) == i:
                return sides[0] == sides[1] == sides[2] == sides[3]
            
            # options are 4 sides for each stick
            for j in range(4):
                if matchsticks[i] + sides[j] <= a:
                    sides[j] += matchsticks[i]
                    res = dfs(i + 1)
                    sides[j] -= matchsticks[i]
                    if res: 
                        return True
            
            return False

        return dfs(0)
                

                    


        


