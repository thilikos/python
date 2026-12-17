"""Recursive conventional multiplication for square matrices of any size."""
from fillt import fillt
from multR import multR

def recmult(A, B):
    n = len(A)
    C = multR(fillt(A), fillt(B))
    return [row[:n] for row in C[:n]]
