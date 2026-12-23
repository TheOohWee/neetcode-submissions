class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        d = [[x**2 + y**2, x, y] for x, y in points]

        heapq.heapify(d)

        return [heapq.heappop(d)[1:] for _ in range(k)]
