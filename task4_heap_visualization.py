import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    """Binary tree node"""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Recursive function for adding edges and nodes to the graph.

    Args:
        graph: NetworkX graph object
        node: Current node
        pos: Dictionary of node positions
        x, y: Current coordinates
        layer: Current tree level
    """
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


def draw_tree(tree_root):
    """
    Visualizes a binary tree.

    Args:
        tree_root: Root of the tree (Node)
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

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


def build_heap_tree(heap_array):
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


def visualize_heap(heap_array):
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
