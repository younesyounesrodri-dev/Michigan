import numpy as np
class LinearRegression:
    def __init__(self):
        self.weights=None
        self.bias=None

    def fit(self,X,y):
        n_samples=X.shape[0]
        X_b=np.c_[np.ones((n_samples,1)),X]
        theta=np.linalg.pinv(X_b)@y
        self.bias=theta[0]
        self.weights=theta[1:]
        return self
    def predict(self,X):
        return X@self.weights+self.bias
    
X=np.array([[300],[350],[400],[450],[500]])
y=np.array([1500,1750,2000,2250,2500])

model=LinearRegression()
model.fit(X,y)
model.predict(X)
X_new=np.array([[600],[650]])
y_pred=model.predict(X_new)
print(model.bias)
print(model.weights)
print(y_pred)





