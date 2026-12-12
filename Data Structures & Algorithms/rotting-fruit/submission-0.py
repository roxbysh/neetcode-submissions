class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #for loop for any 2s and add them to a starting points list
        ROWS = len(grid)
        COLS = len(grid[0])
        startPoints = []
        fresh = 0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    startPoints.append([i, j])
                elif grid[i][j] == 1:
                    fresh += 1
        
        q = deque()


        print(startPoints)
        for i in startPoints:
            q.append((i[0], i[1])) 
        
        minutes = 0
        directions = [[0,1], [0,-1], [1,0], [-1, 0]]
        while fresh > 0 and q:
            for _ in range(len(q)):
                r, c = q.popleft()
                
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if (row in range(ROWS) and col in range(COLS)
                        and grid[row][col] == 1):
                        grid[row][col] = 2
                        q.append((row,col))
                        fresh -= 1
            minutes+=1
        return minutes if fresh == 0 else -1 
                 
        