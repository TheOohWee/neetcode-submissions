class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        q = deque()
        q.append(["0000", 0])
        visited = set(deadends) 

        while q:
            combo, turns = q.popleft()
            if combo in visited:
                continue
            if combo == target: 
                return turns

            visited.add(combo) 
            for i in range(4):
                for step in (-1, 1):
                    digit = (int(combo[i]) + step) % 10
                    nxt = combo[:i] + str(digit) + combo[i + 1:]
                    q.append((nxt, turns + 1))

        return -1