class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottingQueue = deque()
        freshFruit = 0
        numCol = len(grid)
        numRow = len(grid[0])
        minutes = 0

        for i in range(numCol):
            for j in range(numRow):
                if grid[i][j] == 1:
                    freshFruit += 1
                elif grid[i][j] == 2:
                    rottingQueue.append((i,j))

        while len(rottingQueue) > 0 and freshFruit > 0:
            for _ in range(0, len(rottingQueue), 1):
                curx, cury = rottingQueue.popleft()
                for dx, dy in (1,0),(0,1),(-1,0),(0,-1):
                    canidatex = curx + dx
                    canidatey = cury + dy
                    if 0 <= canidatex < numCol and 0<= canidatey < numRow and grid[canidatex][canidatey] == 1:
                        rottingQueue.append((canidatex, canidatey))
                        freshFruit -= 1
                        grid[canidatex][canidatey] = 2
            minutes += 1
        
        if freshFruit > 0:
            return -1
        return minutes