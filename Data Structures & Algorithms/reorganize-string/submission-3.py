class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = defaultdict(int)

        for ch in s:
            counts[ch] += 1
        
        maxHeap = [[-c, ch] for ch, c in counts.items()]
        heapq.heapify(maxHeap)
        res = ""
        prev = None

        while prev or maxHeap:
            if not maxHeap and prev:
                return ""
            
            c, ch = heapq.heappop(maxHeap)
            res += ch
            c += 1

            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None

            if c != 0:
                prev = [c, ch]
                
        return res