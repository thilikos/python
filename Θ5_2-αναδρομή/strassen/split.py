"""Split a square matrix into four equal quadrants."""
import numpy as np

def split(A):
    A = np.asarray(A)
    if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] % 2:
        raise ValueError("A must be a square matrix with an even dimension.")
    l = A.shape[0] // 2
    return A[:l, :l], A[:l, l:], A[l:, :l], A[l:, l:]
