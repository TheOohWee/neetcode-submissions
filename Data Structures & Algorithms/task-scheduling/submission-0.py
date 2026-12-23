class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # X Y 1 X Y 
        # A B C 1 A 1 1 1 A 

        d = defaultdict(int) 
        time = 0

        for i in range(len(tasks)):
            d[tasks[i]] += 1

        maxHeap = [-c for c in d.values()]
        heapq.heapify(maxHeap)

        q = deque() 

        while q or maxHeap: 
            time += 1

            if maxHeap:
                c = 1 + heapq.heappop(maxHeap)
                if c != 0:
                    q.append([c, time + n])

            if q and q[0][1] == time:
                a = q.popleft()[0]
                heapq.heappush(maxHeap, a) 
        
        return time

            
        
