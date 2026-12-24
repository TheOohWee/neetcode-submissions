class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        for i, t in enumerate(tasks): 
            t.append(i)
        tasks.sort(key=lambda t: t[0])

        # [enqueue time, processing time, index]

        time = 0
        minHeap = []
        res = []
        c = 0

        while minHeap or c < len(tasks):
            while c < len(tasks) and time >= tasks[c][0]:
                heapq.heappush(minHeap, [tasks[c][1], tasks[c][2]])
                c += 1
            if not minHeap:
                time = tasks[c][0]
            else:
                proc_t, i = heapq.heappop(minHeap)
                time += proc_t 
                res.append(i)

        return res