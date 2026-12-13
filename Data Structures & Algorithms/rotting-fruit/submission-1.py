class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottingQueue = deque()
        numColumns= len(grid)
        numRows = len(grid[0])
        freshfruit = 0
        for i in range(0, numColumns,1):
            for j in range(0, numRows,1):
                if grid[i][j] == 2:
                    rottingQueue.append((i,j))
                elif grid[i][j] == 1:
                    freshfruit += 1
                    
        levelCount = 0
        while len(rottingQueue) > 0 and freshfruit >0:
            for _ in range(len(rottingQueue)): 
                curx, cury = rottingQueue.popleft()
                for dx, dy in (0,1),(1,0),(-1,0),(0,-1):
                    dxcur = curx + dx
                    dycur = cury + dy
                    if (0 <= dxcur < numColumns and 0 <= dycur < numRows) and grid[curx + dx][cury + dy] == 1:
                        freshfruit -=1
                        grid[curx + dx][cury + dy] = 2
                        rottingQueue.append((curx + dx, cury + dy))
            levelCount +=1
        if freshfruit > 0:
            return -1
        return levelCount
        
         

        #[[1,1,0],   [[1,1,0],   [[1,1,0],  [[1,2,0],
        #[0,1,1], -> [0,1,2], -> [0,2,2] -> [0,2,2]  ->all
        #[0,1,2]].   [0,2,2]].   [0,2,2]]   [0,2,2]]

        # 1, 0 1
        # 1, 0,1 ->-1
        # 1, 0,2