import math

def softmax(scores: list[float]) -> list[float]:
    res=[]
    maxi=max(scores)

    exp=[math.exp(k-maxi) for k in scores]
    sumx=sum(exp)

    for k in exp:
        res.append(k/sumx)
    
    return res