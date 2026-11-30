import numpy as np

def to_categorical(nums, n_col=None):
    # Your code here
    res=[]

    if not n_col:
        n_col=max(nums)+1

    ind=np.eye(n_col)

    for x in nums:        
        res.append(ind[x])
    
    return np.array(res)
    