"""Conventional recursive matrix multiplication."""
import numpy as np
from split import split

def multR(A, B):
    A, B = np.asarray(A), np.asarray(B)
    if A.ndim != 2 or B.ndim != 2 or A.shape != B.shape or A.shape[0] != A.shape[1]:
        raise ValueError("multR expects equally sized square matrices.")
    if A.shape[0] == 1:
        return A * B
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)
    C11 = multR(A11, B11) + multR(A12, B21)
    C12 = multR(A11, B12) + multR(A12, B22)
    C21 = multR(A21, B11) + multR(A22, B21)
    C22 = multR(A21, B12) + multR(A22, B22)
    return np.block([[C11, C12], [C21, C22]])
