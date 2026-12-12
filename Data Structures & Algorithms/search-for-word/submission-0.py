class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path = set()
        def dfs(i, j, k):
            if k == len(word):
                return True
            if (i < 0 or i >= len(board) or 
                j < 0 or j >= len(board[0]) or
                word[k] != board[i][j] or
                (i,j) in path):
                return False
            
            path.add((i,j))
            res = (dfs(i + 1, j, k+1) or
                dfs(i-1, j, k+1) or
                dfs(i,j+1, k+1) or
                dfs(i,j-1, k+1))
            path.remove((i,j))
            return res
        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(r,c,0): return True
        return False
        
            