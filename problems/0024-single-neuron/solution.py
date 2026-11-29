import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    pre=[]

    for fea in features:
        pred=0
        for w,x in zip(weights,fea):
            pred+=w*x
        pred+=bias

        pre.append(1/(1+math.exp(-pred)))
    
    sig=0

    for i in range(len(labels)):
        sig+=(labels[i]-pre[i])**2


    return pre, sig/len(labels)





