import matplotlib.pyplot as plt

from MeshTriangle import MeshTriangle, fill

plt.close('all')
plt.axis('off')
r = 8
x = [0, 3, 1]
y = [0, 0, 2]
fill(x, y, [1, 1, 1])
# No "hold on" needed: matplotlib keeps drawing on the same axes
MeshTriangle(x, y, r)
plt.show()
