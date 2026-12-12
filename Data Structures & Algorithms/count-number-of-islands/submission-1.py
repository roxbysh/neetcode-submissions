class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0

        for i in range(0,len(grid)):
            for j in range(0, len(grid[0])):
                count += self.dfs(i, j, visited, grid)
        return count

    #for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
    # nr, nc = r + dr, c + dc
    def dfs(self, x :int, y:int, visited, grid:List[List[str]]) -> int:
        if (x,y) in visited or x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]) or grid[x][y] == "0":
            return 0
        visited.add((x,y))
        self.dfs(x+1, y, visited, grid)
        self.dfs(x, y+1, visited, grid)
        self.dfs(x-1, y, visited, grid)
        self.dfs(x, y-1, visited, grid) 
        return 1



    # ["0","1","1","1","0"],
#     ["0","1","0","1","0"],
#     ["1","1","0","0","0"],
#     ["0","0","0","0","0"]
#   ]