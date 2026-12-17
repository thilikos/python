"""Pad a square matrix with zeros to the next power-of-two size."""
import numpy as np

def fillt(A):
    A = np.asarray(A)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A must be square.")
    l = A.shape[0]
    r = 1 if l <= 1 else 2 ** int(np.ceil(np.log2(l)))
    X = np.zeros((r, r), dtype=A.dtype)
    X[:l, :l] = A
    return X
