class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        preCount = [0] * numCourses

        for src, dst in prerequisites:
            preCount[dst] += 1
            adj[src].append(dst)
    
        q = deque()
        for i in range(numCourses):
            if preCount[i] == 0:
                q.append(i)
        finished = 0
        while q:
            crs = q.popleft()
            finished += 1
            for nei in adj[crs]:
                preCount[nei] -= 1
                if preCount[nei] == 0:
                    q.append(nei)
        return finished == numCourses

