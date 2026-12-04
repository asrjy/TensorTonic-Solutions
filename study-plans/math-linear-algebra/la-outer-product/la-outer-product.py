import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    u = np.asarray(u)
    v = np.asarray(v)
    return np.asarray([[x * u_i for x in v] for u_i in u])