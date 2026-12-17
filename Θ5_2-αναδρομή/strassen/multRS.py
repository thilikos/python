"""Strassen recursive matrix multiplication."""
import numpy as np
from split import split

def multRS(A, B):
    A, B = np.asarray(A), np.asarray(B)
    if A.ndim != 2 or B.ndim != 2 or A.shape != B.shape or A.shape[0] != A.shape[1]:
        raise ValueError("multRS expects equally sized square matrices.")
    if A.shape[0] == 1:
        return A * B
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)
    M1 = multRS(A11 + A22, B11 + B22)
    M2 = multRS(A21 + A22, B11)
    M3 = multRS(A11, B12 - B22)
    M4 = multRS(A22, B21 - B11)
    M5 = multRS(A11 + A12, B22)
    M6 = multRS(A21 - A11, B11 + B12)
    M7 = multRS(A12 - A22, B21 + B22)
    C11 = M1 + M4 - M5 + M7
    C12 = M3 + M5
    C21 = M2 + M4
    C22 = M1 - M2 + M3 + M6
    return np.block([[C11, C12], [C21, C22]])
