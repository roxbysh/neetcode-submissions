class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        preMap = {i: [] for i in range(numCourses)}

        for src, dst in prerequisites:
            indegree[dst] += 1
            preMap[src].append(dst)

        vertQueue = deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                vertQueue.append(n)
        finish = 0
        while vertQueue:
            node = vertQueue.popleft()
            finish += 1
            for nei in preMap[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    vertQueue.append(nei)
        return finish == numCourses
    #Input: numCourses = 2, prerequisites = [[0,1],[1,0]]- > false 
    # o(N + V )
