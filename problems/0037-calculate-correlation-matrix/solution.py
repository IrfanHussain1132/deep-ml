
import numpy as np

def calculate_correlation_matrix(X, Y=None):
    if Y is None:
        Y = X

    corr = np.corrcoef(X, Y, rowvar=False)

    return corr[:X.shape[1], X.shape[1]:]
