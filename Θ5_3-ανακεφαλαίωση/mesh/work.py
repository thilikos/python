from random import random as rand

import matplotlib.pyplot as plt


def fill(x, y, color):
    # Like Octave's fill: a filled polygon with a black outline
    plt.fill(x, y, facecolor=color, edgecolor='black', linewidth=0.5)


def MeshTriangle(x, y, L):
    if L == 0:
        # fill(x, y, [1, 0, 1])
        # fill(x, y, [rand(), rand(), rand()])
        # fill(x, y, 'b')
        fill(x, y, [rand(), rand(), rand()])
    else:
        # Python counts from 0: x[0] is Octave's x(1)
        a = [(x[0] + x[1]) / 2, (x[1] + x[2]) / 2, (x[2] + x[0]) / 2]
        b = [(y[0] + y[1]) / 2, (y[1] + y[2]) / 2, (y[2] + y[0]) / 2]
        fill(a, b, [rand(), rand(), rand()])
        plt.pause(0.001)  # drawnow
        MeshTriangle([x[0], a[0], a[2]], [y[0], b[0], b[2]], L - 1)
        MeshTriangle([x[1], a[1], a[0]], [y[1], b[1], b[0]], L - 1)
        MeshTriangle([x[2], a[2], a[1]], [y[2], b[2], b[1]], L - 1)


plt.close('all')
plt.axis('off')
r = 8
x = [0, 3, 1]
y = [0, 0, 2]
fill(x, y, [1, 1, 1])
# No "hold on" needed: matplotlib keeps drawing on the same axes
MeshTriangle(x, y, r)
plt.show()
