# Transpose Matrix : rows of a matrix are written at column 

# Example of not square matrix:  [ [1,2,3], transpose of matrix is : [ [1, 4],
# num of rows != num of cols      [4,5,6] ]                           [2, 5],   
#                                                                      [3, 6] ]

# Approach1: In case of not square matrix, need extra space to do transpose
# 
def Transpose_matrix_not_square(mat):
    rows=len(mat)
    cols=len(mat[0])
    transpose=[]            # extra space (marix) needed 
    for j in range(cols):     # loop over columns
        new_row=[]
        for i in range(rows):           # loop over rows
            new_row.append(mat[i][j])
        transpose.append(new_row)
    return transpose


print(Transpose_matrix_not_square([[1,2,3],[4,5,6]]))

#Square matrix: num of rows = num of cols 
#Example :  [1,2,3]                     [1,4,7]
#           [4,5,6]  Transpose -->      [2,5,8]
#           [7,8,9]                     [3,6,9]

# Approach2 Square matrix :  we want to swap elements across the diagonal of a squre matrix
# here no need to extra space to transpose of a matrix  . 


def Transpose_matrix_Square(mat):
    length=len(mat)
    for i in range(0,length):
        for j in range(i+1,length):        # i+1 used to avoid double swapping we only swap the upper triangle 
            mat[i][j],mat[j][i]=mat[j][i],mat[i][j]
    return mat

print(Transpose_matrix_Square([[1,2,3],[4,5,6],[7,8,9]]))        
        

     

