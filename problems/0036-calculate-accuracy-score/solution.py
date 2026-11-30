import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    cnt=0
    for i in range(len(y_pred)):
        if y_pred[i]==y_true[i]:
            cnt+=1
    
    return cnt/len(y_pred)