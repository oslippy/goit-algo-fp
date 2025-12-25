import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Binary tree node"""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Adds edges and nodes to the graph for visualization"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def generate_color(step, total_steps):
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


def dfs_iterative(root):
    """
    Depth-first search (DFS) traversal using a stack (without recursion).

    Args:
        root: Root of the tree

    Returns:
        list: List of nodes in traversal order
    """
    if not root:
        return []

    visited = []
    stack = [root]

    while stack:
        node = stack.pop()
        if node:
            visited.append(node)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

    return visited


def bfs_iterative(root):
    """
    Breadth-first search (BFS) traversal using a queue (without recursion).

    Args:
        root: Root of the tree

    Returns:
        list: List of nodes in traversal order
    """
    if not root:
        return []

    visited = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            visited.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return visited


def visualize_traversal(root, traversal_type="dfs"):
    """
    Visualizes tree traversal with color coding.

    Args:
        root: Root of the tree
        traversal_type: Type of traversal ('dfs' or 'bfs')
    """
    if not root:
        print("Дерево порожнє!")
        return

    if traversal_type.lower() == "dfs":
        visited_nodes = dfs_iterative(root)
        title = "Обхід дерева в глибину (DFS)"
    else:
        visited_nodes = bfs_iterative(root)
        title = "Обхід дерева в ширину (BFS)"

    total_steps = len(visited_nodes)
    for step, node in enumerate(visited_nodes):
        node.color = generate_color(step, total_steps)

    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

    for node in visited_nodes:
        if node.id in tree.nodes():
            tree.nodes[node.id]["color"] = node.color

    colors = [tree.nodes[node]["color"] for node in tree.nodes()]
    labels = {node: tree.nodes[node]["label"] for node in tree.nodes()}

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
    print(" -> ".join([str(node.val) for node in visited_nodes]))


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
