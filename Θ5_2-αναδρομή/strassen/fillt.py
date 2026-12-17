"""Pad a square matrix with zeros to the next power-of-two size."""
def fillt(A):
    n = len(A)
    size = 1
    while size < n:
        size *= 2

    padded = []
    for i in range(size):
        row = []
        for j in range(size):
            if i < n and j < n:
                row.append(A[i][j])
            else:
                row.append(0)
        padded.append(row)

    return padded
