class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = defaultdict(int)
        res = []

        for ch in s:
            counts[ch] += 1

        minHeap = [[-c, ch] for ch, c in counts.items()]
        heapq.heapify(minHeap)
        prev = None

        while minHeap or prev: 
            if not minHeap:
                return ""

            c, ch = heapq.heappop(minHeap)
            res.append(ch)
            c += 1

            if prev: 
                heapq.heappush(minHeap, prev) 
                prev = None

            if c != 0:
                prev = [c, ch]

        return "".join(res)