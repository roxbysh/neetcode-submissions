class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        visited = [[0 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        for i, v in enumerate(grid):
            for j, jv in enumerate(grid[0]):
                print(grid[i][j], visited[i][j])
                if grid[i][j] == "1" and visited[i][j] == 0:
                    self.bfs(grid,visited,(i,j))
                    res += 1
        return res
    def bfs(self, grid, visited, current):
        queue = deque([current])
        visited[current[0]][current[1]] = 1
        directions = [
            (0,1),
            (0,-1),
            (1,0),
            (-1,0)
        ]
        while queue:
            r, c= queue.popleft()
            for i in directions:
                dr = r + i[0]
                dc = c + i[1]
                if 0 <= dr < len(grid) and 0<= dc < len(grid[0]):
                    if grid[dr][dc] == "1" and visited[dr][dc] == 0:
                        visited[dr][dc] = 1
                        queue.append([dr,dc])