import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a = np.asarray(a, dtype= np.float32)
    b = np.asarray(b, dtype= np.float32)

    # a_norm = np.sum(np.sqrt(a**2))
    # b_norm = np.sum(np.sqrt(b**2))

    a_norm = np.linalg.norm(a)
    b_norm = np.linalg.norm(b)

    if a_norm == 0 or b_norm == 0:
        return 0.0

    return (np.dot(a, b))/(a_norm * b_norm)