# matrix 90 degree rotation clockwise 
# Example :[[1,2,3],                         [ [7,4,1],
#           [4,5,6],   after rotation --->    [8,5,2],
#           [7,8,9]]                          [9,6,3] ]


# Approach1 Basic :
# mat[i][j]=mat[0][1] postion after rotation mat[1][2]=mat[j][n-i-1] , where n=len(matrix)
# for i in range(n):
#    for j in  range(n):
#           result[j][n-i-1]=mat[i][j]
# print(result) 




# Approach2: 
# 1st Transpose the given matrix  
# perform swap operation on each row (reverse each row )

# Example :[[1,2,3]                         [ [1,4,7],                    [ [7,4,1],
#           [4,5,6],   after Transpose --->   [2,5,8], ----> reverse rows   [8,5,2],   final rotate matrix
#           [7,8,9]]                          [3,6,9] ]                     [9,6,3] ]


def rotate_90D_clockwise(mat):
    # perform transpose operation
    n=len(mat)
    for i in range(0,n):
        for j in range(i+1,n):
            mat[i][j],mat[j][i] = mat[j][i],mat[i][j]
    
    # reverse rows
    for i in range(0,n):      # itarate each row 
        start=0
        end=n-1
        while start < end:    # help to swap column element
            mat[i][start],mat[i][end] = mat[i][end],mat[i][start]
            start+=1
            end-=1
    return mat


print("90 degree clockwise rotate matrix:",rotate_90D_clockwise([[1,2,3],[4,5,6],[7,8,9]]))                