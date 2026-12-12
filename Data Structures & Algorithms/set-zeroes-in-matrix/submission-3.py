class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        def changeZeros(matrix, row, col):
            print(row, col)
            for i in range(row +1, len(matrix)):
                matrix[i][col] = 0
            for i in range(0, row):
                matrix[i][col] = 0
            for i in range(col+1, len(matrix[0])):
                matrix[row][i] = 0
            for i in range(0, col):
                matrix[row][i] = 0
        zeroSet = set()
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    zeroSet.add((i,j))
        for i in zeroSet:
            changeZeros(matrix, i[0], i[1])

