"""Σύγκριση τριών μεθόδων πολλαπλασιασμού πινάκων: κλασική, αναδρομική, Strassen."""
import random


def rmatr(x, q):
    """Δημιουργεί τετραγωνικό πίνακα με τυχαίους ακεραίους στο [0, q)."""
    if x < 0 or int(x) != x or q <= 0:
        raise ValueError("x must be a non-negative integer and q must be positive.")
    n = int(x)
    return [[random.randint(0, q - 1) for j in range(n)] for i in range(n)]


def matrm(A, B):
    """Πολλαπλασιάζει δύο πίνακες που αναπαρίστανται ως λίστες από λίστες."""
    rows, common, columns = len(A), len(B), len(B[0])
    return [
        [sum(A[i][k] * B[k][j] for k in range(common)) for j in range(columns)]
        for i in range(rows)
    ]


def fillt(A):
    """Συμπληρώνει τετραγωνικό πίνακα με μηδενικά, ώστε το μέγεθός του να γίνει η επόμενη δύναμη του 2."""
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


def split(A):
    """Χωρίζει τετραγωνικό πίνακα σε τέσσερις ίσους υποπίνακες."""
    n = len(A)
    half = n // 2
    A11 = [row[:half] for row in A[:half]]
    A12 = [row[half:] for row in A[:half]]
    A21 = [row[:half] for row in A[half:]]
    A22 = [row[half:] for row in A[half:]]
    return A11, A12, A21, A22


def add(A, B):
    """Προσθέτει δύο πίνακες ίδιου μεγέθους."""
    return [[A[i][j] + B[i][j] for j in range(len(A[i]))] for i in range(len(A))]


def subtract(A, B):
    """Αφαιρεί τον πίνακα B από τον πίνακα A."""
    return [[A[i][j] - B[i][j] for j in range(len(A[i]))] for i in range(len(A))]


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


def recmult(A, B):
    """Κλασικός αναδρομικός πολλαπλασιασμός για τετραγωνικούς πίνακες οποιουδήποτε μεγέθους."""
    n = len(A)
    C = multR(fillt(A), fillt(B))
    return [row[:n] for row in C[:n]]


def recmultS(A, B):
    """Πολλαπλασιασμός Strassen για τετραγωνικούς πίνακες οποιουδήποτε μεγέθους."""
    n = len(A)
    C = multRS(fillt(A), fillt(B))
    return [row[:n] for row in C[:n]]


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
