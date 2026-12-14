class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visited = set()
        
        for c in range(numCourses):
            if not self.dfs(c,visited,preMap):
                return False
        return True

    def dfs(self, crs, visited, preMap)-> bool:
        if crs in visited: return False
        if preMap[crs] == []:
            return True
        
        visited.add(crs)
        for pre in preMap[crs]:
            if not self.dfs(pre, visited, preMap):
                return False
        
        visited.remove(crs)
        preMap[crs] = []
        return True


        

        # numCourses = 2, prerequisites = [[0,1],[1,0]] -> circular dependancy so no way to so
        # numCourses = 3, prerequisites = [[0,1][1,2][0,2]] > true
