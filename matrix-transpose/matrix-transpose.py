import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A_t = []
    temp = []
    for i in range(len(A[0])):
        for j in range(len(A)):
            temp.append(A[j][i])
        A_t.append(temp)
        temp = []

    return np.asarray(A_t)