"""Strassen multiplication for square matrices of any size."""
import numpy as np
from fillt import fillt
from multRS import multRS

def recmultS(A, B):
    A, B = np.asarray(A), np.asarray(B)
    if A.ndim != 2 or B.ndim != 2 or A.shape[0] != A.shape[1] or B.shape[0] != B.shape[1] or A.shape != B.shape:
        raise ValueError("A and B must be equally sized square matrices.")
    n = A.shape[0]
    return multRS(fillt(A), fillt(B))[:n, :n]
