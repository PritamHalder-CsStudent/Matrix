# Find Saddle point of a matrix 
# saddle point: An element which is min in row and max in column 

# Example : [[3,1,7],
#            [2,4,8],         saddle point fount at (2,0) with value 5 
#            [5,9,6] ]


def Saddle_point(mat):
    rows=len(mat)
    cols=len(mat)
    saddle=[]
    
    for i in range(rows):
        # 1. find minimum elements in the row 
        row_min=min(mat[i])
        col_index=mat[i].index(row_min)
        
        # 2. check if this element is maximum in its column
        col_max=mat[0][col_index] # assume frist element in column is max
        for r in range(rows):
            if mat[r][col_index] > col_max:
                col_max=mat[r][col_index]
        if row_min == col_max:
            saddle.append((i,col_index,row_min))
    return saddle



print(Saddle_point([[3,1,7],[2,4,8],[5,9,6]]))            


 