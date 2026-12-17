"""Strassen recursive matrix multiplication."""
from split import split

def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[i]))] for i in range(len(A))]

def subtract(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[i]))] for i in range(len(A))]

def multRS(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)
    M1 = multRS(add(A11, A22), add(B11, B22))
    M2 = multRS(add(A21, A22), B11)
    M3 = multRS(A11, subtract(B12, B22))
    M4 = multRS(A22, subtract(B21, B11))
    M5 = multRS(add(A11, A12), B22)
    M6 = multRS(subtract(A21, A11), add(B11, B12))
    M7 = multRS(subtract(A12, A22), add(B21, B22))
    C11 = add(subtract(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(add(subtract(M1, M2), M3), M6)

    half = n // 2
    return ([C11[i] + C12[i] for i in range(half)]
            + [C21[i] + C22[i] for i in range(half)])
