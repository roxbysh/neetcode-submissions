class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {x : [] for x in range(numCourses)}
        preReq = [0] * numCourses

        for pre, crs in prerequisites:
            adj[pre].append(crs)
            preReq[crs] += 1

        finished = 0
        q = deque()

        for crs in range(numCourses):
            if preReq[crs] == 0:
                q.append(crs)

        while q:
            cur = q.popleft()
            finished +=1
            for nei in adj[cur]:
                preReq[nei] -=1
                if preReq[nei] == 0:
                    q.append(nei)

        return finished == numCourses
                

        ## Input: numCourses = 2, prerequisites = [[0,1]] -> True
        ## Input: numCourses = 2, prerequisites = [[0,1],[1,0]] -> False