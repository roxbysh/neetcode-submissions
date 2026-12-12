class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for i in words:
            self.insert(i,root)
        rows, cols= len(board), len(board[0])
        res, visited = set(),set()
        def dfs(row, col, node, word):
            if  (row < 0 or row == rows
                or col < 0 or col == cols
                or (row,col) in visited
                or board[row][col] not in node.children):
                return

            visited.add((row, col))
            node = node.children[board[row][col]]
            word += board[row][col]
            if node.endOfWord:
                res.add(word)
            dfs(row+1, col, node, word)
            dfs(row-1, col, node, word)
            dfs(row, col+1, node, word)
            dfs(row, col-1, node, word)
            visited.remove((row,col))

        for i in range(rows):
            for j in range(cols):
                dfs(i, j,root,"")
        
        return list(res)

        
    def insert (self, word, node)->None:
        cur = node
        for char in word:
            if char not in cur.children:
                cur.children[char] = TrieNode()
            cur = cur.children[char]
        cur.endOfWord = True

        