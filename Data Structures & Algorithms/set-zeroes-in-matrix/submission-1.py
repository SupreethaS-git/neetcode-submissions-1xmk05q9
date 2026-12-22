class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows=len(matrix)
        col=len(matrix[0])

        firstRowZero=False

        for r in range(rows):
            for c in range(col):
                if matrix[r][c]==0:
                    matrix[0][c]=0

                    if r>0:
                        matrix[r][0]=0
                    else:
                        firstRowZero=True

        for r in range(1,rows):
            for c in range(1,col):
                if matrix[0][c]==0 or matrix[r][0]==0:
                    matrix[r][c]=0

        if matrix[0][0] == 0:
            for r in range(rows):
                matrix[r][0] = 0

        for c in range(col):
            if firstRowZero:
                matrix[0][c]=0
        
        