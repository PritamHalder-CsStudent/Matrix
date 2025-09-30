# matrix 90 degree Anti-clockwise rotation 
# Example :[[1,2,3],                                        [ [3,6,9],
#           [4,5,6],   after Anti-clockwise rotation --->     [2,5,8],
#           [7,8,9]]                                          [1,4,7] ]


# Approach 1: 
# reverse the all rows 
# perfrom transpose operation 

def rotate_90D_AntiClockwise(mat):
    n=len(mat)
    # reverse all rows
    for i in range(0,n):
        start=0
        end=n-1
        while start < end:
            mat[i][start],mat[i][end]=mat[i][end],mat[i][start]
            start+=1
            end-=1
    
    # perform transpose 
    for i in range(n):
        for j in range(i+1,n):
               mat[i][j],mat[j][i]=mat[j][i],mat[i][j]
    return mat


print("After matrix 90 degree Anti-clockwise rotation :",rotate_90D_AntiClockwise([[1,2,3],[4,5,6],[7,8,9]]))              
