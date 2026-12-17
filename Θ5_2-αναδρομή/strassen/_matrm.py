"""Multiply two matrices represented as lists of lists."""
def matrm(A, B):
    if len(A) == 0 or len(B) == 0:
        raise ValueError("Matrices must not be empty.")
    if len(A[0]) != len(B):
        raise ValueError("The number of columns of A must equal the number of rows of B.")

    rows, common, columns = len(A), len(B), len(B[0])
    return [
        [sum(A[i][k] * B[k][j] for k in range(common)) for j in range(columns)]
        for i in range(rows)
    ]
