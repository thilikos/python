"""Multiply two matrices represented as lists of lists."""
def matrm(A, B):
    rows, common, columns = len(A), len(B), len(B[0])
    return [
        [sum(A[i][k] * B[k][j] for k in range(common)) for j in range(columns)]
        for i in range(rows)
    ]
