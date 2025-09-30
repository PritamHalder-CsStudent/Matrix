# Input a matrix and print the matrix
# In python we create a 1d matrix and then create another 1d array name as row , 
# the row matrix is append to 1d matrix 


rows=int(input("Enter num of rows:"))
cols=int(input("Enter num of columns:"))
matrix=[]
print("Enter value of matrix:")
for i in range(0,rows):
    row=[]
    for j in range(0,cols):
       value=int(input(f"Enter element at {i}{j}:"))
       row.append(value)
    matrix.append(row)   

print(matrix)        