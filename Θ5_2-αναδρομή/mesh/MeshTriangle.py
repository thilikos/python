"""Recursive subdivision of a triangle, translated from MeshTriangle.m."""
import matplotlib.pyplot as plt
import numpy as np

def MeshTriangle(x, y, L, ax=None, rng=None):
    """Draw recursive triangle subdivisions.

    x, y: three vertex coordinates; L: recursion depth.
    """
    if ax is None:
        _, ax = plt.subplots()
    if rng is None:
        rng = np.random.default_rng()

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) != 3 or len(y) != 3:
        raise ValueError("x and y must each contain exactly three coordinates.")
    if L < 0 or int(L) != L:
        raise ValueError("L must be a non-negative integer.")

    color = rng.random(3)
    if L == 0:
        ax.fill(x, y, color=color)
    else:
        a = np.array([(x[0]+x[1])/2, (x[1]+x[2])/2, (x[2]+x[0])/2])
        b = np.array([(y[0]+y[1])/2, (y[1]+y[2])/2, (y[2]+y[0])/2])
        ax.fill(a, b, color=color)
        MeshTriangle([x[0], a[0], a[2]], [y[0], b[0], b[2]], L-1, ax, rng)
        MeshTriangle([x[1], a[1], a[0]], [y[1], b[1], b[0]], L-1, ax, rng)
        MeshTriangle([x[2], a[2], a[1]], [y[2], b[2], b[1]], L-1, ax, rng)
    return ax
