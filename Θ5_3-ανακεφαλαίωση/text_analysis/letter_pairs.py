import random
import unicodedata

from genesis_old_testament import genesis_old_testament_text


def clean(text):
    """Κρατά μόνο τα ελληνικά γράμματα και τα κενά, ως κεφαλαία χωρίς τόνους."""
    # Η μορφή NFD χωρίζει κάθε γράμμα από τους τόνους/πνεύματά του:
    # π.χ. το 'ἐ' γίνεται 'ε' + ψιλή.
    text = unicodedata.normalize('NFD', text)

    result = ''
    for c in text:
        if unicodedata.combining(c):            # τόνος, πνεύμα, υπογεγραμμένη...
            continue
        if 'α' <= c <= 'ω' or 'Α' <= c <= 'Ω':  # ελληνικό γράμμα (και το ς)
            result += c.upper()
        elif c.isspace():                       # κενό, tab, αλλαγή γραμμής
            result += ' '

    # Οι αριθμοί και τα σημεία στίξης που σβήσαμε αφήνουν διπλά κενά:
    # τα ενώνουμε σε ένα.
    return ' '.join(result.split())


# Τα 25 σύμβολα του καθαρού κειμένου: το κενό και τα 24 κεφαλαία γράμματα.
LETTERS = ' ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ'


def pair_probabilities(text):
    """Επιστρέφει πίνακα 25x25: το P[i][j] είναι η πιθανότητα,
    μετά το σύμβολο LETTERS[i], το επόμενο σύμβολο να είναι το LETTERS[j]."""
    n = len(LETTERS)

    # 1. Μετράμε πόσες φορές το γράμμα a ακολουθείται από το γράμμα b.
    counts = [[0] * n for _ in range(n)]
    for k in range(len(text) - 1):
        i = LETTERS.index(text[k])
        j = LETTERS.index(text[k + 1])
        counts[i][j] += 1

    # 2. Διαιρούμε κάθε γραμμή με το άθροισμά της,
    #    ώστε τα στοιχεία κάθε γραμμής να αθροίζουν σε 1.
    P = [[0.0] * n for _ in range(n)]
    for i in range(n):
        total = sum(counts[i])
        if total > 0:
            for j in range(n):
                P[i][j] = counts[i][j] / total
    return P


def print_table(P):
    """Τυπώνει τον πίνακα P στοιχισμένο, με τις πιθανότητες ως ποσοστά (%).
    Γραμμή = τρέχον σύμβολο, στήλη = επόμενο σύμβολο.
    Το κενό εμφανίζεται ως '_' και οι μηδενικές τιμές ως '-'."""
    labels = LETTERS.replace(' ', '_')

    # Επικεφαλίδα: τα 25 σύμβολα των στηλών.
    line = '  '
    for b in labels:
        line += '%5s' % b
    print(line)

    # Μία γραμμή για κάθε σύμβολο.
    for i in range(len(labels)):
        line = labels[i] + ' '
        for j in range(len(labels)):
            if P[i][j] == 0:
                line += '%5s' % '-'
            else:
                line += '%5.1f' % (100 * P[i][j])
        print(line)


def generate_text(P, length, start=' '):
    """Παράγει τυχαίο κείμενο με length σύμβολα. Ξεκινά από το σύμβολο start
    και κάθε επόμενο σύμβολο το διαλέγει τυχαία, με πιθανότητες
    τη γραμμή του πίνακα P που αντιστοιχεί στο τρέχον σύμβολο."""
    result = ''
    current = start
    for _ in range(length):
        i = LETTERS.index(current)
        # random.choices διαλέγει ένα στοιχείο της LETTERS,
        # όπου το LETTERS[j] έχει πιθανότητα P[i][j].
        current = random.choices(LETTERS, weights=P[i])[0]
        result += current
    return result


# ---------------------------------------------------------------------
# Δίγραμμα: δύο διαδοχικά σύμβολα, π.χ. 'ΚΑ'. Υπάρχουν 25 * 25 = 625.
# Το δίγραμμα LETTERS[i] + LETTERS[j] έχει αριθμό (γραμμή) 25 * i + j.
# ---------------------------------------------------------------------

def digram_index(a, b):
    """Ο αριθμός (0 έως 624) του διγράμματος a + b."""
    return len(LETTERS) * LETTERS.index(a) + LETTERS.index(b)


# Τα 625 δίγραμμα, με τη σειρά των αριθμών τους: '  ', ' Α', ..., 'ΩΩ'.
DIGRAMS = [a + b for a in LETTERS for b in LETTERS]


def digram_frequencies(text):
    """Επιστρέφει λίστα 625 στοιχείων: το F[d] είναι η σχετική συχνότητα
    (πιθανότητα) του διγράμματος DIGRAMS[d] στο κείμενο."""
    counts = [0] * len(DIGRAMS)
    for k in range(len(text) - 1):
        counts[digram_index(text[k], text[k + 1])] += 1

    total = sum(counts)
    return [c / total for c in counts]


def triple_probabilities(text):
    """Επιστρέφει πίνακα 625x25: το T[d][j] είναι η πιθανότητα,
    μετά το δίγραμμα DIGRAMS[d], το επόμενο σύμβολο να είναι το LETTERS[j]."""
    n = len(LETTERS)

    # 1. Μετράμε πόσες φορές το δίγραμμα ab ακολουθείται από το σύμβολο c.
    counts = [[0] * n for _ in range(n * n)]
    for k in range(len(text) - 2):
        d = digram_index(text[k], text[k + 1])
        j = LETTERS.index(text[k + 2])
        counts[d][j] += 1

    # 2. Διαιρούμε κάθε γραμμή με το άθροισμά της.
    #    Τα δίγραμμα που δεν εμφανίζονται ποτέ μένουν με γραμμή από μηδενικά.
    T = [[0.0] * n for _ in range(n * n)]
    for d in range(n * n):
        total = sum(counts[d])
        if total > 0:
            for j in range(n):
                T[d][j] = counts[d][j] / total
    return T


def generate_text_digrams(T, F, length):
    """Παράγει τυχαίο κείμενο με length σύμβολα.
    Τα δύο πρώτα σύμβολα είναι ένα δίγραμμα που διαλέγεται με βάση
    τις συχνότητες F. Κάθε επόμενο σύμβολο διαλέγεται με βάση τη γραμμή
    του πίνακα T που αντιστοιχεί στα δύο τελευταία σύμβολα."""
    result = random.choices(DIGRAMS, weights=F)[0]

    while len(result) < length:
        d = digram_index(result[-2], result[-1])
        if sum(T[d]) == 0:
            # Σπάνια περίπτωση: το δίγραμμα υπάρχει μόνο στο τέλος του
            # κειμένου, άρα δεν ξέρουμε τι το ακολουθεί. Βάζουμε κενό.
            result += ' '
        else:
            result += random.choices(LETTERS, weights=T[d])[0]
    return result


# ---------------------------------------------------------------------
# Τρίγραμμα: τρία διαδοχικά σύμβολα, π.χ. 'ΚΑΙ'. Υπάρχουν 25**3 = 15625.
# Το τρίγραμμα LETTERS[i] + LETTERS[j] + LETTERS[k]
# έχει αριθμό (γραμμή) 625 * i + 25 * j + k.
# ---------------------------------------------------------------------

def trigram_index(a, b, c):
    """Ο αριθμός (0 έως 15624) του τριγράμματος a + b + c."""
    n = len(LETTERS)
    return n * n * LETTERS.index(a) + n * LETTERS.index(b) + LETTERS.index(c)


# Τα 15625 τρίγραμμα, με τη σειρά των αριθμών τους: '   ', '  Α', ..., 'ΩΩΩ'.
TRIGRAMS = [a + b + c for a in LETTERS for b in LETTERS for c in LETTERS]


def trigram_frequencies(text):
    """Επιστρέφει λίστα 15625 στοιχείων: το F[t] είναι η σχετική συχνότητα
    (πιθανότητα) του τριγράμματος TRIGRAMS[t] στο κείμενο."""
    counts = [0] * len(TRIGRAMS)
    for k in range(len(text) - 2):
        counts[trigram_index(text[k], text[k + 1], text[k + 2])] += 1

    total = sum(counts)
    return [c / total for c in counts]


def quad_probabilities(text):
    """Επιστρέφει πίνακα 15625x25: το Q[t][j] είναι η πιθανότητα,
    μετά το τρίγραμμα TRIGRAMS[t], το επόμενο σύμβολο να είναι το LETTERS[j]."""
    n = len(LETTERS)

    # 1. Μετράμε πόσες φορές το τρίγραμμα abc ακολουθείται από το σύμβολο d.
    counts = [[0] * n for _ in range(n ** 3)]
    for k in range(len(text) - 3):
        t = trigram_index(text[k], text[k + 1], text[k + 2])
        j = LETTERS.index(text[k + 3])
        counts[t][j] += 1

    # 2. Διαιρούμε κάθε γραμμή με το άθροισμά της.
    #    Τα τρίγραμμα που δεν εμφανίζονται ποτέ μένουν με γραμμή από μηδενικά.
    Q = [[0.0] * n for _ in range(n ** 3)]
    for t in range(n ** 3):
        total = sum(counts[t])
        if total > 0:
            for j in range(n):
                Q[t][j] = counts[t][j] / total
    return Q


def generate_text_trigrams(Q, F, length):
    """Παράγει τυχαίο κείμενο με length σύμβολα.
    Τα τρία πρώτα σύμβολα είναι ένα τρίγραμμα που διαλέγεται με βάση
    τις συχνότητες F. Κάθε επόμενο σύμβολο διαλέγεται με βάση τη γραμμή
    του πίνακα Q που αντιστοιχεί στα τρία τελευταία σύμβολα."""
    result = random.choices(TRIGRAMS, weights=F)[0]

    while len(result) < length:
        t = trigram_index(result[-3], result[-2], result[-1])
        if sum(Q[t]) == 0:
            # Σπάνια περίπτωση: το τρίγραμμα υπάρχει μόνο στο τέλος του
            # κειμένου, άρα δεν ξέρουμε τι το ακολουθεί. Βάζουμε κενό.
            result += ' '
        else:
            result += random.choices(LETTERS, weights=Q[t])[0]
    return result



# ---------------------------------------------------------------------
# Τετράγραμμα: τέσσερα διαδοχικά σύμβολα, π.χ. 'ΘΕΟΣ'.
# Υπάρχουν 25**4 = 390625. Το τετράγραμμα
# LETTERS[i] + LETTERS[j] + LETTERS[k] + LETTERS[l]
# έχει αριθμό (γραμμή) 15625 * i + 625 * j + 25 * k + l.
# ---------------------------------------------------------------------

def tetragram_index(a, b, c, d):
    """Ο αριθμός (0 έως 390624) του τετραγράμματος a + b + c + d."""
    n = len(LETTERS)
    return (n ** 3 * LETTERS.index(a) + n ** 2 * LETTERS.index(b)
            + n * LETTERS.index(c) + LETTERS.index(d))


# Τα 390625 τετράγραμμα, με τη σειρά των αριθμών τους: '    ', ..., 'ΩΩΩΩ'.
TETRAGRAMS = [a + b + c + d for a in LETTERS for b in LETTERS
              for c in LETTERS for d in LETTERS]


def tetragram_frequencies(text):
    """Επιστρέφει λίστα 390625 στοιχείων: το F[t] είναι η σχετική συχνότητα
    (πιθανότητα) του τετραγράμματος TETRAGRAMS[t] στο κείμενο."""
    counts = [0] * len(TETRAGRAMS)
    for k in range(len(text) - 3):
        counts[tetragram_index(text[k], text[k + 1],
                               text[k + 2], text[k + 3])] += 1

    total = sum(counts)
    return [c / total for c in counts]


def quint_probabilities(text):
    """Επιστρέφει πίνακα 390625x25: το R[t][j] είναι η πιθανότητα,
    μετά το τετράγραμμα TETRAGRAMS[t], το επόμενο σύμβολο να είναι το LETTERS[j]."""
    n = len(LETTERS)

    # 1. Μετράμε πόσες φορές το τετράγραμμα abcd ακολουθείται από το σύμβολο e.
    counts = [[0] * n for _ in range(n ** 4)]
    for k in range(len(text) - 4):
        t = tetragram_index(text[k], text[k + 1], text[k + 2], text[k + 3])
        j = LETTERS.index(text[k + 4])
        counts[t][j] += 1

    # 2. Διαιρούμε κάθε γραμμή με το άθροισμά της.
    #    Τα τετράγραμμα που δεν εμφανίζονται ποτέ μένουν με γραμμή από μηδενικά.
    R = [[0.0] * n for _ in range(n ** 4)]
    for t in range(n ** 4):
        total = sum(counts[t])
        if total > 0:
            for j in range(n):
                R[t][j] = counts[t][j] / total
    return R


def generate_text_tetragrams(R, F, length):
    """Παράγει τυχαίο κείμενο με length σύμβολα.
    Τα τέσσερα πρώτα σύμβολα είναι ένα τετράγραμμα που διαλέγεται με βάση
    τις συχνότητες F. Κάθε επόμενο σύμβολο διαλέγεται με βάση τη γραμμή
    του πίνακα R που αντιστοιχεί στα τέσσερα τελευταία σύμβολα."""
    result = random.choices(TETRAGRAMS, weights=F)[0]

    while len(result) < length:
        t = tetragram_index(result[-4], result[-3], result[-2], result[-1])
        if sum(R[t]) == 0:
            # Σπάνια περίπτωση: το τετράγραμμα υπάρχει μόνο στο τέλος του
            # κειμένου, άρα δεν ξέρουμε τι το ακολουθεί. Βάζουμε κενό.
            result += ' '
        else:
            result += random.choices(LETTERS, weights=R[t])[0]
    return result

if __name__ == '__main__':
    text = clean(genesis_old_testament_text())

    P = pair_probabilities(text)
    print_table(P)

    print(generate_text(P, 500))
    print()

    T = triple_probabilities(text)
    F = digram_frequencies(text)
    print(generate_text_digrams(T, F, 1000))
    print()

    Q = quad_probabilities(text)
    F3 = trigram_frequencies(text)
    print(generate_text_trigrams(Q, F3, 1000))
    print()

    R = quint_probabilities(text)
    F4 = tetragram_frequencies(text)
    print(generate_text_tetragrams(R, F4, 1000))
