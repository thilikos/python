"""Strassen multiplication for square matrices of any size."""
from fillt import fillt
from multRS import multRS

def recmultS(A, B):
    n = len(A)
    C = multRS(fillt(A), fillt(B))
    return [row[:n] for row in C[:n]]
