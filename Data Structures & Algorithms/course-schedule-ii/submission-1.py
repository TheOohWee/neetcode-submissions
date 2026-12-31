class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        q = deque() 
        dependences = defaultdict(list) # prerequitite key : all dependence
        degrees = defaultdict(int)
        res = []

        for a, b in prerequisites:
            dependences[b].append(a) 
            degrees[a] += 1
        
        for c in range(numCourses):
            if degrees[c] == 0:
                q.append(c)
            
        while q:
            course = q.popleft()
            res.append(course)
            for nxt in dependences[course]:
                degrees[nxt] -= 1
                if degrees[nxt] == 0:
                    q.append(nxt)

        return res if len(res) == numCourses else []
