import numpy as np
A=np.array([1,4,3],[5,2,3])
B=np.array([4,3,1],[8,7,6])

print("shape:",A.shape)
print("dimensions:",B.ndim)
print("size:",A.size)

C=A.reshape(3,2)
print("totat:",np.sum(C,axis=0))
print("mean:",np.mean(C,axis=1))
print("variance:",np.var(C))
print("standare deviation:",np.std(C))

v1=np.array(1,2)
v2=np.array(3,4)
print("dot product:",np.dot(v1,v2))
lengh=np.linalg.norm(v1)
print("length:",lengh)
print("expand",np.expand_dims(A,axis=0))


C=np.concatenate(A,C)
D=C.flatten()
print("flatten:",D)
print("concatenate:",C)

