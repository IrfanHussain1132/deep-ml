import numpy as np

def make_diagonal(x):
    # Your code here
    
    
    res=np.zeros((len(x),len(x)))
    # print(res)

    for i in range(len(x)):
        res[i][i]=x[i]
    
    return res