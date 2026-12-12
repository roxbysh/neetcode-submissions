class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #create an adjacency list with the course and their prereqs
        adj = {i:[] for i in range(numCourses)}
        indegree =[0] * numCourses
        #maybe make a queue and add all the prer
        for src, dst in prerequisites:
            indegree[dst] += 1
            adj[src].append(dst)
        
        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)
            
        finish, output = 0, []
        while q:
            course = q.popleft()
            output.append(course)
            finish +=1
            for nei in adj[course]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        return output[::-1] if finish == numCourses else []
