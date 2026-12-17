"""Recursive conventional multiplication for square matrices of any size."""
from fillt import fillt
from multR import multR

def recmult(A, B):
    n = len(A)
    if n != len(B):
        raise ValueError("A and B must be equally sized square matrices.")
    return multR(fillt(A), fillt(B))[:n, :n]
