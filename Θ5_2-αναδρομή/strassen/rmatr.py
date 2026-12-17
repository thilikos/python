"""Generate a square matrix of random integers in [0, q)."""
import random

def rmatr(x, q):
    if x < 0 or int(x) != x or q <= 0:
        raise ValueError("x must be a non-negative integer and q must be positive.")
    n = int(x)
    return [[random.randint(0, q - 1) for j in range(n)] for i in range(n)]
