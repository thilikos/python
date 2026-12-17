"""Split a square matrix into four equal quadrants."""
def split(A):
    n = len(A)
    half = n // 2
    A11 = [row[:half] for row in A[:half]]
    A12 = [row[half:] for row in A[:half]]
    A21 = [row[:half] for row in A[half:]]
    A22 = [row[half:] for row in A[half:]]
    return A11, A12, A21, A22
