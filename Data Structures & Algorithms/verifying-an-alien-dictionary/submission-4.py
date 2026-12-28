class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        a = defaultdict(int)
        for i in range(len(order)):
            a[order[i]] = i
        
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            for j in range(len(w1)):
                if len(w2) == j:
                    return False
                elif a[w1[j]] < a[w2[j]]:
                    break
                elif a[w1[j]] == a[w2[j]]:
                    continue
                else:
                    return False
        
        return True
