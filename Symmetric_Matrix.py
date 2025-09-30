# Symmetric matrix: Symmetric matrix is a square matrix(m X n) where m = n  , and TRanspose of matrix is 
# equal to original matrix called Symmetric matrix. A = Transpose(A)

# Example : 
#  Matrix A   [[1,2,3],                                          [[1,2,3],
#              [2,5,6],        transpose --->                     [2,5,6],  same matrix
#              [3,6,9] ]                                          [3,6,9] ]
#                                                                         


def Check_Symmetric_matrix(mat):
    rows=len(mat)
    cols=len(mat[0])
    if rows != cols:  # if matrix is not square matrix then return false
        return False
    for i in range(rows):
        for j in range(cols):
            if mat[i][j] != mat[j][i]:
                return False
    return True


print("check Symmetric:",Check_Symmetric_matrix([[1,2,3],[2,5,6],[3,6,9]]))        
                                                                       