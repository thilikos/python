"""Generate a square matrix of random integers in [0, q)."""
import numpy as np

def rmatr(x, q, rng=None):
    if x < 0 or int(x) != x or q <= 0:
        raise ValueError("x must be a non-negative integer and q must be positive.")
    rng = np.random.default_rng() if rng is None else rng
    return rng.integers(0, q, size=(int(x), int(x)))
