class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        degrees = defaultdict(int)
        prq = defaultdict(list)

        for a, b in prerequisites:
            degrees[a] += 1
            prq[b].append(a)
        
        q = deque()
        for course in range(numCourses): 
            if degrees[course] == 0:
                q.append(course)
        
        while q:
            course = q.popleft()
            for c in prq[course]:
                degrees[c] -= 1
                if degrees[c] == 0:
                    q.append(c)
    
        for i in range(numCourses):
            if degrees[i] != 0:
                return False

        return True