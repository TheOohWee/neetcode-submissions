class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        maxHeap = []
        res = []
        if a != 0:
            heapq.heappush(maxHeap, [-a, 'a'])
        if b != 0:
            heapq.heappush(maxHeap, [-b, 'b'])
        if c != 0:
            heapq.heappush(maxHeap, [-c, 'c'])

        while maxHeap: 
            c, ch = heapq.heappop(maxHeap)

            if len(res) >= 2 and ch == res[-1] == res[-2]:
                if not maxHeap:
                    break
                c2, ch2 = heapq.heappop(maxHeap)
                res.append(ch2)
                if c2 + 1 != 0:
                    heapq.heappush(maxHeap, [c2 + 1, ch2])
                heapq.heappush(maxHeap, [c, ch])
            else:
                res.append(ch)
                if c + 1 != 0:
                    heapq.heappush(maxHeap, [c + 1, ch])

        return "".join(res)