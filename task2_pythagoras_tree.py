from typing import TYPE_CHECKING

import matplotlib.pyplot as plt
import matplotlib.patches as patches

if TYPE_CHECKING:
    from matplotlib.axes import Axes


def draw_pythagoras_tree(
    ax: "Axes", x1: float, y1: float, x2: float, y2: float, depth: int, max_depth: int
) -> None:
    """
    Recursive function for drawing Pythagoras tree.

    Args:
        ax: Matplotlib axes object
        x1, y1: Coordinates of the first point of the square base
        x2, y2: Coordinates of the second point of the square base
        depth: Current recursion level
        max_depth: Maximum recursion level
    """
    if depth > max_depth:
        return

    dx = x2 - x1
    dy = y2 - y1

    x3 = x2 - dy
    y3 = y2 + dx
    x4 = x1 - dy
    y4 = y1 + dx

    square = patches.Polygon(
        [(x1, y1), (x2, y2), (x3, y3), (x4, y4)],
        closed=True,
        edgecolor="black",
        facecolor="lightblue",
        linewidth=1,
    )
    ax.add_patch(square)

    x5 = x4 + 0.5 * (dx - dy)
    y5 = y4 + 0.5 * (dx + dy)

    x6 = x4 + 0.5 * (dx + dy)
    y6 = y4 + 0.5 * (dy - dx)

    draw_pythagoras_tree(ax, x4, y4, x5, y5, depth + 1, max_depth)
    draw_pythagoras_tree(ax, x5, y5, x3, y3, depth + 1, max_depth)


def create_pythagoras_tree(recursion_level: int = 5) -> None:
    """
    Creates and visualizes the Pythagoras tree fractal.

    Args:
        recursion_level: Recursion level (number of tree levels)
    """
    fig, ax = plt.subplots(1, 1, figsize=(12, 10))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-5, 5)
    ax.set_ylim(0, 10)
    ax.set_title(
        f"Дерево Піфагора (рівень рекурсії: {recursion_level})",
        fontsize=14,
        fontweight="bold",
    )

    x1, y1 = -0.5, 0
    x2, y2 = 0.5, 0

    draw_pythagoras_tree(ax, x1, y1, x2, y2, 0, recursion_level)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("=== Завдання 2: Дерево Піфагора ===\n")

    try:
        level = int(input("Введіть рівень рекурсії (рекомендовано 5-7): ") or "5")
        if level < 0:
            level = 5
            print("Використано значення за замовчуванням: 5")
    except ValueError:
        level = 5
        print("Невірне значення. Використано значення за замовчуванням: 5")

    create_pythagoras_tree(level)
