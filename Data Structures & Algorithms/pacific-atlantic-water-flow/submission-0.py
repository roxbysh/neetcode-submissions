class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = []
        ROWS = len(heights)
        COLS = len(heights[0])
        pac, atl = set(), set()

        def dfs(row,col,visit,lastHeight):
            if ((row,col) in visit or row < 0 or col < 0 
                or row == ROWS or col == COLS
                or heights[row][col] < lastHeight):
                return
            visit.add((row, col))
            dfs(row+1, col, visit, heights[row][col])
            dfs(row-1, col, visit, heights[row][col])
            dfs(row, col-1, visit, heights[row][col])
            dfs(row, col+1, visit, heights[row][col])

        for i in range(ROWS):
            dfs(i, 0, pac, heights[i][0])
            dfs(i, COLS-1, atl, heights[i][COLS-1])

        for j in range(COLS):
            dfs(0, j, pac, heights[0][j])
            dfs(ROWS-1, j, atl, heights[ROWS-1][j])

        for i in range(ROWS):
            for j in range(COLS):
                if (i,j) in pac and (i,j) in atl:
                    res.append([i,j])
        
        return res