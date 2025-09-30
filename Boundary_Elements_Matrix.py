# Boundary elements of a matrix 
# the task is traverse the boundary elements in clockwise order, starting from the top left element
# Example : [[1,2,3,4],
#            [5,6,7,8],        Boundary elements: 1,2,3,4,8,12,11,10,9,5
#            [9,10,11,12] ]


def Boundary_Elements(mat):
    len_row=len(mat)
    len_col=len(mat[0])
    left=0
    right=len_col-1
    top=0
    down=len_row-1
    result=[]
    
    # print first row left to right
    for i in range(left,right+1):
        result.append(mat[top][i])
    top+=1
    # print the last column from top to down 
    for i in range(top,down+1):
        result.append(mat[i][right])
    right-=1
    # print the last row from right to left
    if top<=down:
        for i in range(right,left-1,-1):
            result.append(mat[down][i])
        down-=1
        
    
    # print frist column from down to top
    if left<=right:
        for i in range(down,top-1,-1):
            result.append(mat[i][left])
        left+=1
    return result


print("Boundary Elements of matrix are:",Boundary_Elements([[1,2,3,4],[5,6,7,8],[9,10,11,12]]))        
            
        