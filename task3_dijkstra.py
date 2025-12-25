import heapq
from collections import defaultdict


class Graph:
    """Class for representing a weighted graph"""

    def __init__(self):
        self.graph = defaultdict(dict)

    def add_edge(self, u, v, weight):
        """
        Adds an edge between vertices u and v with weight.

        Args:
            u: Starting vertex
            v: Ending vertex
            weight: Edge weight
        """
        self.graph[u][v] = weight
        self.graph[v][u] = weight

    def get_neighbors(self, vertex):
        """Returns neighbors of the vertex with their weights"""
        return self.graph[vertex].items()


def dijkstra_with_heap(graph, start):
    """
    Dijkstra's algorithm for finding shortest paths using a binary heap.

    Args:
        graph: Graph object
        start: Starting vertex

    Returns:
        dict: Dictionary of shortest distances from start to all vertices
        dict: Dictionary of predecessors for path reconstruction
    """
    distances = {vertex: float("infinity") for vertex in graph.graph}
    distances[start] = 0

    previous = {vertex: None for vertex in graph.graph}

    priority_queue = [(0, start)]
    heapq.heapify(priority_queue)

    visited = set()

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        for neighbor, weight in graph.get_neighbors(current_vertex):
            if neighbor in visited:
                continue

            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def get_path(previous, start, end):
    """
    Reconstructs the path from start to end using the predecessors dictionary.

    Args:
        previous: Dictionary of predecessors
        start: Starting vertex
        end: Ending vertex

    Returns:
        list: List of vertices in the path
    """
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] != start:
        return []

    return path


if __name__ == "__main__":
    print("=== Завдання 3: Алгоритм Дейкстри з бінарною купою ===\n")

    graph = Graph()

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)
    graph.add_edge("D", "F", 6)
    graph.add_edge("E", "F", 3)

    start_vertex = "A"

    print(f"Початкова вершина: {start_vertex}\n")

    distances, previous = dijkstra_with_heap(graph, start_vertex)

    print("Найкоротші відстані від вершини", start_vertex, "до всіх інших вершин:")
    print("-" * 50)
    for vertex in sorted(distances.keys()):
        if distances[vertex] != float("infinity"):
            path = get_path(previous, start_vertex, vertex)
            print(
                f"  {start_vertex} -> {vertex}: {distances[vertex]:.1f} (шлях: {' -> '.join(path)})"
            )
        else:
            print(f"  {start_vertex} -> {vertex}: недосяжна")

    print("\n" + "=" * 50)
