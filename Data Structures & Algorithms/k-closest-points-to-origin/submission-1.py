from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # points[i] = [xi, yi] so points[i][1] gives us xi
        # sqrt( ((x1 - x2)^2 + (y1 - y2)^2) ) so sqrt((x^2 + y^2))
        # minheap of distances and hashmap that maps from distance to a points

        lookup = defaultdict(list)
        d = []
        result = []

        for x, y in points: 
            a = sqrt(x**2 + y**2)
            lookup[a].append([x, y])

        for x, y in points:
            d.append(sqrt(x**2 + y**2))
        heapq.heapify(d)

        for _ in range(k):
            n = heapq.heappop(d)
            result.append(lookup[n].pop())
        
        return result


