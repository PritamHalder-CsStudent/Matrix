# Matrix spiral traversal 
# Example: [ [1,2,3],
#            [4,5,6],      Spiral traversal is -- 1 2 3 6 9 8 7 4 5
#           [7,8,9] ]



def matrix_spiral_traversal(mat):
    len_matrix=len(mat)
    top=0
    bottom=len_matrix-1
    left=0
    right=len_matrix-1
    result=[]
    
    while top <=bottom and left <=right:
        # print top row from left to right
        for i in range(left,right+1):
            result.append(mat[top][i])
        top+=1
        # print right column from top to bottom 
        for i in range(top,bottom+1):
            result.append(mat[i][right])
        right-=1
        # print bottom row from right to left(if exist)
        if top <= bottom:
            for i in range(right,left-1,-1):
                result.append(mat[bottom][i])
            bottom-=1
        # print left column from bottom to top (if exist)
        if left <= right:
            for i in range(bottom,top-1,-1):
                result.append(mat[i][left])
            left+=1
    return result


print("Spiral traversal is:",matrix_spiral_traversal([[1,2,3],[4,5,6],[7,8,9]]))                                
            