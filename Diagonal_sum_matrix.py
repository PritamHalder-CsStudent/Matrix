# Diagonal sum of matrix 

# Main diagonal : elements where row index = column index ---> mat[i][i]
# Secondary diagonal: elements where row index and column index ---> mat[i][n-i-1] where n is length of matrix 

# Basic Approach: using two loop  
def Diagonal_sum(mat):
    len_mat=len(mat)
    sum=0
    for i in range(0,len_mat):
        for j in range(0,len_mat):
            if i == j:
                sum+=mat[i][j]
    sum+=mat[0][len_mat-1] + mat[len_mat-1][0]
    return sum


print("Matrix both Diagonal Sum:",Diagonal_sum([[1,2,3],[4,5,6],[7,8,9]]))   

# Approach2: O(n) time complexity

def Diagonal_sum_Matrix(mat):
    sum=0
    len_mat=len(mat)
    for i in range(len_mat):
        sum+=mat[i][i]   # main diagonal 
        sum+=mat[i][len_mat-i-1] # secondary diagonal 
    if len_mat%2 !=0:            # length of matrix is odd then we substract the center value(ecounted twice)
        sum=sum-mat[len_mat//2][len_mat//2]
    return sum


print("Diagonal sum:",Diagonal_sum_Matrix([[1,2,3],[4,5,6],[7,8,9]]))
                
                