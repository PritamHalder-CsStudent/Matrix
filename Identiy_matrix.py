# Identity matrix:It is a square matrix where main diagonal values are 1 and other position value is 0 called Identity matrix
# main diagonal of matrix mean :  i=j , mat[0][0],mat[1],[1]....
# Example of Identiy matrix: [ [1,0,0],
#                              [0,1,0],
#                              [0,0,1] ]


def check_Identity_matrix(mat):
    length=len(mat)
    indx=0
    for i in range(0,length):
       for j in range(0,length):
            if i == j and mat[i][j] != 1:  # if diagonal cell dose not contain 1 then it return false
               return False
               break    # no need to check all cell (all etaration)
            if i != j and mat[i][j] != 0:   # if other cell excluding diagonal  does not contain 0 then it return false
                return False
                break
    return True


print(check_Identity_matrix([[1,0,0],[0,1,0],[0,0,1]]))    