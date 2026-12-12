class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [[0,1],[0,-1],[-1,0],[1,0]]
        n = len(board)
        m = len(board[0])
        # define a dfs to change all the 
        # Os connected to the edges of the board to Ts

        def dfs(r, c):
            if (r not in range(len(board)) or 
                c not in range(len(board[0])) or board[r][c] != 'O'):
                return
            board[r][c] = 'T'
            for dr, dc in directions:
                dfs(r+dr, c+dc)
            
        # the only case where the we cant change a region Os to Xs is when they are
        # in on the edge of the board
        for i in range(n):
            if board[i][0] == 'O':
                dfs(i,0)
            if board[i][m-1] == 'O':
                dfs(i,m-1)
        for j in range(m):
            if board[0][j] == 'O':
                dfs(0, j)
            if board[n-1][j] == 'O':
                dfs(n-1, j)

        #change all remaining Os to Xs 

        for i in range(n):
            for j in range(m):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
    
        #change all remaining Ts back to Os
        for i in range(n):
            for j in range(m):
                if board[i][j] == 'T':
                    board[i][j] = 'O'

        print(board) 
        

        
        