import numpy as np
A=np.random.normal(0,1,(3,2))
B=np.random.normal(0,5,(4,2))

print("shape:",A.shape)
print("B shape:",B.shape)

print("first 10 elements of A:",A[A>0][:10])
print("first2 10 elements of B:",B[B>0][:10])

print("stnadard deviation of A:",np.std(A))
print("stnadard deviation of B:",np.std(B))

X=np.random.normal(0,1,(2,2))
print("matrix X:",X)
print("determinant of X:",np.linalg.det(X))
print("inverse of X:",np.linalg.inv(X))
print("eigenvalues of X:",np.linalg.eigvals(X))
print("rank of X:",np.linalg.matrix_rank(X))