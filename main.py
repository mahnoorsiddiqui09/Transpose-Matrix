import numpy as np
#Create a 3x3 matrix with numbers from 1 to 9.
matrix = np.array([[1,2,3],
                   [4,5,6],
                   [7,8,9]])

#Find the transpose of the matrix.
transpose = matrix.T
print("The original matrix is \n" , matrix)
print("The tanspose is \n" , transpose)

#Multiply the matrix by itself.
mul = np.dot(matrix,matrix)
print("The multiply of matix is \n" , mul)