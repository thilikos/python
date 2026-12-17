"""Σύγκριση τριών μεθόδων πολλαπλασιασμού πινάκων: κλασική, αναδρομική, Strassen."""
import random


def matrm(A, B):
    """Πολλαπλασιάζει δύο τετραγωνικούς πίνακες n x n (λίστες από λίστες)."""
    n = len(A)
    C = [[0] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C


def add(A, B):
    """Προσθέτει δύο τετραγωνικούς πίνακες n x n."""
    n = len(A)
    C = [[0] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] + B[i][j]
    return C

def subtract(A, B):
    """Αφαιρεί τον πίνακα B από τον πίνακα A (τετραγωνικοί πίνακες n x n)."""
    n = len(A)
    C = [[0] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] - B[i][j]
    return C


def split(A):
    """Χωρίζει τετραγωνικό πίνακα σε τέσσερις ίσους υποπίνακες."""
    n = len(A)
    half = n // 2
    A11 = [row[:half] for row in A[:half]]
    A12 = [row[half:] for row in A[:half]]
    A21 = [row[:half] for row in A[half:]]
    A22 = [row[half:] for row in A[half:]]
    return A11, A12, A21, A22




def multR(A, B):
    """Κλασικός αναδρομικός πολλαπλασιασμός πινάκων (το μέγεθος πρέπει να είναι δύναμη του 2)."""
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


def multRS(A, B):
    """Αναδρομικός πολλαπλασιασμός πινάκων με τη μέθοδο Strassen (το μέγεθος πρέπει να είναι δύναμη του 2)."""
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


n = 4  # για τις multR, multRS το n πρέπει να είναι δύναμη του 2
A = [[random.randint(0, 9) for j in range(n)] for i in range(n)]
B = [[random.randint(0, 9) for j in range(n)] for i in range(n)]




print("A:")
for row in A:
    print(*row)

print("B:")
for row in B:
    print(*row)

print("A * B using matrm:")
for row in matrm(A, B):
    print(*row)

print("A * B using multR:")
for row in multR(A, B):
    print(*row)

print("A * B using multRS:")
for row in multRS(A, B):
    print(*row)
