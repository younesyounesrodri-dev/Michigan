from curses.ascii import VT

import numpy as np
C=np.array([1,4],[5,2])
b=np.array([4,3])

print("shape:",C.shape)
print("dimensions:",C.ndim)
print("size:",C.size)

print("matrix_multiplication:",np.dot(C,b))
print("matrix_multiplication:",C@C)
print("determinant:",np.linalg.det(C))
print("inverse:",np.linalg.inv(C))
print("solve:",np.linalg.solve(C,b))
print("rank:",np.linalg.matrix_rank(C))


eigenvalues,eigenvectors=np.linalg.eig(C)
print("eigenvalues:",eigenvalues)
print("eigenvectors:",eigenvectors)

D=np.array([[1,2],[3,4],[5,6]])
ATA=D.T@D
eigenvalues=np.linalg.eigvalsh(ATA)
print("eigenvalues of ATA:",eigenvalues)
singalar_values=np.sqrt(eigenvalues)
print("singalar values:",singalar_values)

U,S,V=np.linalg.svd(D)
print("U:",U)
print("S:",S)
print("VT:",VT)
Sigma=np.diag(S)
print("Sigma:",Sigma)

P=np.array([[1,2],[3,4],[5,2]])
y=np.array([1,2,3])
print("pseudo inverse:",np.linalg.pinv(P))
print("least square solution:",np.linalg.lstsq(P,y,rcond=None)[0])

Q,R=np.linalg.qr(P)
print("Q:",Q)
print("R:",R)
print("Q@R:",Q@R)
