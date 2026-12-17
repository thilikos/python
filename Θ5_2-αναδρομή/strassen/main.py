"""Compare the three matrix multiplication functions."""
from _matrm import matrm
from _recmult import recmult
from _recmultS import recmultS
from rmatr import rmatr

n = 4
A = rmatr(n, 10)
B = rmatr(n, 10)

print("A:")
for row in A:
    print(*row)

print("B:")
for row in B:
    print(*row)

print("A * B using matrm:")
for row in matrm(A, B):
    print(*row)

print("A * B using recmult:")
for row in recmult(A, B):
    print(*row)

print("A * B using recmultS:")
for row in recmultS(A, B):
    print(*row)
