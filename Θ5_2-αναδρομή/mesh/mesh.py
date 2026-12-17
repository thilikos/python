"""Entry point for the recursive triangle mesh example."""
import matplotlib.pyplot as plt
from MeshTriangle import MeshTriangle

def main():
    fig, ax = plt.subplots()
    x = [0, 3, 1]
    y = [0, 0, 2]
    ax.fill(x, y, color="white")
    ax.axis("off")
    ax.set_aspect("equal")
    MeshTriangle(x, y, 3, ax=ax)
    plt.show()

if __name__ == "__main__":
    main()
