from typing import Any

import uuid
import networkx as nx
import matplotlib.pyplot as plt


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
    """
    Recursive function for adding edges and nodes to the graph.

    Args:
        graph: NetworkX graph object
        current_node: Current node
        pos: Dictionary of node positions
        x, y: Current coordinates
        layer: Current tree level
    """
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


def draw_tree(tree_root: Node) -> None:
    """
    Visualizes a binary tree.

    Args:
        tree_root: Root of the tree (Node)
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node_data[1]["color"] for node_data in tree.nodes(data=True)]
    labels = {
        node_data[0]: node_data[1]["label"] for node_data in tree.nodes(data=True)
    }

    plt.figure(figsize=(12, 8))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        with_labels=True,
        font_size=10,
        font_weight="bold",
    )
    plt.title("Візуалізація бінарної купи", fontsize=16, fontweight="bold")
    plt.show()


def build_heap_tree(heap_array: list[Any]) -> Node | None:
    """
    Builds a binary tree from a heap array.

    Args:
        heap_array: Array representing a binary heap

    Returns:
        Node: Root of the tree
    """
    if not heap_array:
        return None

    nodes = [Node(val) for val in heap_array]

    for i in range(len(nodes)):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2

        if left_idx < len(nodes):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(nodes):
            nodes[i].right = nodes[right_idx]

    return nodes[0] if nodes else None


def visualize_heap(heap_array: list[Any]) -> None:
    """
    Visualizes a binary heap from an array.

    Args:
        heap_array: Array representing a binary heap
    """
    if not heap_array:
        print("Купа порожня!")
        return

    root = build_heap_tree(heap_array)
    draw_tree(root)


if __name__ == "__main__":
    print("=== Завдання 4: Візуалізація бінарної купи ===\n")

    print("Приклад 1: Мінімальна купа [1, 3, 2, 7, 5, 4, 6]")
    min_heap_array = [1, 3, 2, 7, 5, 4, 6]
    visualize_heap(min_heap_array)

    print("\nПриклад 2: Бінарна купа [10, 20, 15, 30, 25, 35, 40]")
    larger_heap_array = [10, 20, 15, 30, 25, 35, 40]
    visualize_heap(larger_heap_array)
