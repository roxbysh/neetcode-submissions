class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])

        def dfs (i, j):
            if (0 > i or i == rows or 0 > j or 
            j == cols or (i, j) in visited or 
            grid[i][j] != 1):
                return 0
            visited.add((i, j))
            return 1 + dfs(i+1,j) + dfs(i,j-1) + dfs(i-1,j) + dfs(i,j+1)
        maxSize = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                maxSize = max(maxSize, dfs(i,j))
        return maxSize
        




