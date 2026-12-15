class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        row = 0
        while row<m:
            if target < matrix[row][0]:
                break
            else:
                row+=1
        print(row-1)
        row-=1
        if row==m or row==-1:
            return False
        else:
            k=0
            while k<n:
                if matrix[row][k]==target:
                    return True
                    break
                else:
                    k+=1
            if k==n:
                return False