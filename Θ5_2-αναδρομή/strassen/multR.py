"""Conventional recursive matrix multiplication."""
from split import split

def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[i]))] for i in range(len(A))]

def multR(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)
    C11 = add(multR(A11, B11), multR(A12, B21))
    C12 = add(multR(A11, B12), multR(A12, B22))
    C21 = add(multR(A21, B11), multR(A22, B21))
    C22 = add(multR(A21, B12), multR(A22, B22))

    half = n // 2
    return ([C11[i] + C12[i] for i in range(half)]
            + [C21[i] + C22[i] for i in range(half)])
