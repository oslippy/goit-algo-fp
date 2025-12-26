from typing import Any

import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Binary tree node"""

    def __init__(self, key: Any, color: str = "skyblue") -> None:
        self.left: "Node" | None = None
        self.right: "Node" | None = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(
    graph: nx.DiGraph,
    current_node: Node | None,
    pos: dict[str, tuple[float, float]],
    x: float = 0,
    y: float = 0,
    layer: int = 1,
) -> nx.DiGraph:
    """Adds edges and nodes to the graph for visualization"""
    if current_node is not None:
        graph.add_node(
            current_node.id, color=current_node.color, label=current_node.val
        )
        if current_node.left:
            graph.add_edge(current_node.id, current_node.left.id)
            l = x - 1 / 2**layer
            pos[current_node.left.id] = (l, y - 1)
            add_edges(graph, current_node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if current_node.right:
            graph.add_edge(current_node.id, current_node.right.id)
            r = x + 1 / 2**layer
            pos[current_node.right.id] = (r, y - 1)
            add_edges(graph, current_node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def generate_color(step: int, total_steps: int) -> str:
    """
    Generates a color from dark to light based on traversal order.

    Args:
        step: Current traversal step (0-based)
        total_steps: Total number of steps

    Returns:
        str: Color in HEX format
    """
    if total_steps == 0:
        return "#1296F0"

    ratio = step / (total_steps - 1) if total_steps > 1 else 0

    r_start, g_start, b_start = 0x12, 0x96, 0xF0
    r_end, g_end, b_end = 0xE6, 0xF3, 0xFF

    r = int(r_start + (r_end - r_start) * ratio)
    g = int(g_start + (g_end - g_start) * ratio)
    b = int(b_start + (b_end - b_start) * ratio)

    return f"#{r:02X}{g:02X}{b:02X}"


def dfs_iterative(tree_root: Node | None) -> list[Node]:
    """
    Depth-first search (DFS) traversal using a stack (without recursion).

    Args:
        tree_root: Root of the tree

    Returns:
        list: List of nodes in traversal order
    """
    if not tree_root:
        return []

    visited = []
    stack = [tree_root]

    while stack:
        node = stack.pop()
        if node:
            visited.append(node)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

    return visited


def bfs_iterative(tree_root: Node | None) -> list[Node]:
    """
    Breadth-first search (BFS) traversal using a queue (without recursion).

    Args:
        tree_root: Root of the tree

    Returns:
        list: List of nodes in traversal order
    """
    if not tree_root:
        return []

    visited = []
    queue = deque([tree_root])

    while queue:
        node = queue.popleft()
        if node:
            visited.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return visited


def visualize_traversal(tree_root: Node | None, traversal_type: str = "dfs") -> None:
    """
    Visualizes tree traversal with color coding.

    Args:
        tree_root: Root of the tree
        traversal_type: Type of traversal ('dfs' or 'bfs')
    """
    if not tree_root:
        print("Дерево порожнє!")
        return

    if traversal_type.lower() == "dfs":
        visited_nodes = dfs_iterative(tree_root)
        title = "Обхід дерева в глибину (DFS)"
    else:
        visited_nodes = bfs_iterative(tree_root)
        title = "Обхід дерева в ширину (BFS)"

    total_steps = len(visited_nodes)
    for step, current_node in enumerate(visited_nodes):
        current_node.color = generate_color(step, total_steps)

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    for current_node in visited_nodes:
        if current_node.id in tree.nodes():
            tree.nodes[current_node.id]["color"] = current_node.color

    colors = [tree.nodes[node_id]["color"] for node_id in tree.nodes()]
    labels = {node_id: tree.nodes[node_id]["label"] for node_id in tree.nodes()}

    plt.figure(figsize=(14, 8))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=3000,
        node_color=colors,
        with_labels=True,
        font_size=12,
        font_weight="bold",
        edgecolors="black",
        linewidths=2,
    )
    plt.title(title, fontsize=16, fontweight="bold")
    plt.show()

    print(f"\nПорядок обходу ({traversal_type.upper()}):")
    print(" -> ".join([str(current_node.val) for current_node in visited_nodes]))


if __name__ == "__main__":
    print("=== Завдання 5: Візуалізація обходу бінарного дерева ===\n")

    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    print("Структура дерева:")
    print("        0")
    print("       / \\")
    print("      4   1")
    print("     / \\ /")
    print("    5 10 3")
    print("\n" + "=" * 50)

    print("\n1. Обхід в глибину (DFS):")
    visualize_traversal(root, "dfs")

    print("\n2. Обхід в ширину (BFS):")
    visualize_traversal(root, "bfs")
