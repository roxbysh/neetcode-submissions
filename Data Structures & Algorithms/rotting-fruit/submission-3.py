class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        numCol = len(grid)
        numRow = len(grid[0])
        minutes = 0
        freshFruit = 0
        for i in range(numCol):
            for j in range(numRow):
                if grid[i][j] == 2:
                    q.append((i,j))
                elif grid[i][j] == 1:
                    freshFruit +=1
        
        while q and freshFruit > 0:
            for _ in range(len(q)):
                curi, curj = q.popleft()
                for di, dj in (1,0),(0,1),(-1,0),(0,-1):
                    diCuri = curi + di
                    djCurj = curj + dj
                    if 0 <= diCuri < numCol and 0 <= djCurj < numRow and grid[diCuri][djCurj] == 1:
                        grid[diCuri][djCurj] = 2
                        freshFruit -=1
                        q.append((diCuri, djCurj))
            minutes +=1
        
        if freshFruit > 0:
            return -1
        return minutes
        

                        

                