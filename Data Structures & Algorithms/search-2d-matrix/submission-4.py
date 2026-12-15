class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        row = -1
        for i in range(m):
            if target < matrix[i][0]:
                break
            else:
                row+=1
        print(row)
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
            print(k)
            if k==n:
                return False
             


        