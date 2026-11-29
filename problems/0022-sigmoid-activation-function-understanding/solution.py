import math
import numpy as np
def sigmoid(z: float) -> float:
    
    result = 1/(1+math.exp(-z))
    return result