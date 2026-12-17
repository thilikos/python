"""Multiply two matrices represented as lists of lists."""
import rmatr


def matrm(A, B):
    n = len(A)
#    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

A = rmatr.rmatr(4, 10)
B = rmatr.rmatr(4, 10)

print("A * B using matrm:")
for row in rmatr.rmatr(A, B):
    print(*row)