import numpy as np
x=np.array([1, 2, 3])
y=np.array([4, 5, 6])

A=np.array([[1, 3], [3,2]])
B=np.array([[1,2], [2,3]])

Total=np.sum(A+B)
Average=np.mean(A+B)

dot_result=np.dot(x,y)
matrix_multi=A@B
A_multi=A.T@B

length1=np.linalg.norm(x+y)
length2=np.linalg.norm(2*x+y)

print("Total:",Total)
print("Average:",Average)
print("dot_result:",dot_result)
print("matrix_multi:",matrix_multi)
print("A_multi:",A_multi)
print("length1:",length1)
print("length2:",length2)