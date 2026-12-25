class Solution:
    def carPooling(self, trips: List[List[int]], c: int) -> bool:
        trips.sort(key=lambda t: t[1])

        minHeap = [] # store [end, n]
        cur = 0

        for t in trips:
            n, s, d = t
            while minHeap and minHeap[0][0] <= s:
                cur -= minHeap[0][1]
                heapq.heappop(minHeap)
            cur += n 
            if cur > c:
                return False
            heapq.heappush(minHeap, [d, n])

        return True