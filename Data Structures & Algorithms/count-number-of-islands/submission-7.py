class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islandQueue = deque()
        visited = set()
        numIslands= 0
        for i in range(0, len(grid), 1):
            for j in range(0, len(grid[0]), 1):
                if grid[i][j] == "1" and (i, j) not in visited:
                    islandQueue.append((i,j))
                    visited.add((i,j))
                    numIslands += self.bfs(grid, visited, islandQueue)
        return numIslands

    def bfs(self, grid, visited, islandQueue) -> int:
        while len(islandQueue) > 0:
            for _ in range(len(islandQueue)):
                curx, cury = islandQueue.popleft()
                for dx, dy in (1,0),(0,1),(-1,0),(0,-1):
                    dxcurx = curx + dx
                    dycury = cury + dy
                    if 0 <= dxcurx < len(grid) and 0 <= dycury < len(grid[0]) and grid[dxcurx][dycury] == "1" and (dxcurx, dycury) not in visited:
                        islandQueue.append((dxcurx,dycury))
                        visited.add((dxcurx,dycury))  
        return 1
        


    # ["0","1","1","1","0"],
    # ["0","1","0","1","0"],
    # ["1","1","0","0","0"],
    # ["0","0","1","0","0"]