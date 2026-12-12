class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        for i in range(0, len(matrix)):
            l = 0
            r = len(matrix[i])-1
            if matrix[i][r] < target:
                continue
            while l <= r:
                mid = (r+l)//2
                print(mid, l, r, target, matrix[i][mid])
                if target < matrix[i][mid]:
                    r = mid-1
                elif target > matrix[i][mid]:
                    l = mid+1
                else:
                    return True
        return False
                    