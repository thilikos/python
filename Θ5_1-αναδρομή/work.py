from random import randint, shuffle
import sys

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Ταξινόμηση φυσαλίδας (bubble sort): μετράμε πόσες ανταλλαγές χρειάζονται
# κατά μέσο όρο, για λίστες διαφόρων μεγεθών.

def swap(alist, i):
    alist[i], alist[i + 1] = alist[i + 1], alist[i]
    return alist

def find_illegal_pair(alist):
    i = 0
    while i < len(alist) - 1:
        if alist[i] > alist[i + 1]:
            return i
        i += 1
    return len(alist)

def bubblesort_R(alist):
    i = find_illegal_pair(alist)
    if i == len(alist):
        return alist, 0
    swap(alist, i)
    alist, swaps = bubblesort_R(alist)
    return alist, swaps + 1


def bubblesort_I(alist):
    swaps = 0
    i = find_illegal_pair(alist)
    while i != len(alist):
        swap(alist, i)
        swaps += 1
        i = find_illegal_pair(alist)
    return alist, swaps

n = 2000

scrambled = [randint(0, 99) for i in range(n)]
alist = scrambled.copy()
print("Random list:", scrambled)
orderedlist, swaps = bubblesort_I(alist)
print("Sorted list:", orderedlist)
print("Number of swaps:", swaps)

raise SystemExit

def visualize_bubblesort(alist, interval=150):
    values = alist.copy()
    states = [values.copy()]
    highlighted_pairs = [None]

    i = find_illegal_pair(values)
    while i != len(values):
        highlighted_pairs.append(i)
        states.append(values.copy())
        swap(values, i)
        highlighted_pairs.append(i)
        states.append(values.copy())
        i = find_illegal_pair(values)

    fig, ax = plt.subplots(figsize=(12, 2))
    colors = plt.cm.viridis
    min_value = min(alist) if alist else 0
    max_value = max(alist) if alist else 1
    value_range = max_value - min_value if max_value != min_value else 1

    squares = []
    labels = []
    for position, number in enumerate(states[0]):
        square = plt.Rectangle(
            (position, 0),
            1,
            1,
            facecolor=colors((number - min_value) / value_range),
            edgecolor="white",
            linewidth=1,
        )
        ax.add_patch(square)
        squares.append(square)
        label = ax.text(
            position + 0.5,
            0.5,
            str(number),
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="white",
        )
        labels.append(label)

    ax.set_xlim(0, len(states[0]))
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.axis("off")

    def update(frame):
        state = states[frame]
        pair = highlighted_pairs[frame]

        for square, number, position in zip(squares, state, range(len(state))):
            square.set_facecolor(colors((number - min_value) / value_range))
            labels[position].set_text(str(number))
            if pair is not None and position in (pair, pair + 1):
                square.set_edgecolor("red")
                square.set_linewidth(4)
            else:
                square.set_edgecolor("white")
                square.set_linewidth(1)

        return (*squares, *labels)

    animation = FuncAnimation(
        fig,
        update,
        frames=len(states),
        interval=interval,
        repeat=False,
        blit=False,
    )
    fig._animation = animation
    plt.tight_layout()
    plt.show()
    return animation



visualize_bubblesort(scrambled)


