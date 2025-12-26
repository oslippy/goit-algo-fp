from typing import Any

import heapq
from collections import defaultdict


class Graph:
    """Class for representing a weighted graph"""

    def __init__(self) -> None:
        self.graph: dict[Any, dict[Any, float]] = defaultdict(dict)

    def add_edge(self, u: Any, v: Any, weight: float) -> None:
        """
        Adds an edge between vertices u and v with weight.

        Args:
            u: Starting vertex
            v: Ending vertex
            weight: Edge weight
        """
        self.graph[u][v] = weight
        self.graph[v][u] = weight

    def get_neighbors(self, vertex: Any) -> Any:
        """Returns neighbors of the vertex with their weights"""
        return self.graph[vertex].items()


def dijkstra_with_heap(
    graph_obj: Graph, start: Any
) -> tuple[dict[Any, float], dict[Any, Any]]:
    """
    Dijkstra's algorithm for finding shortest paths using a binary heap.

    Args:
        graph_obj: Graph object
        start: Starting vertex

    Returns:
        dict: Dictionary of shortest distances from start to all vertices
        dict: Dictionary of predecessors for path reconstruction
    """
    distances = {vertex: float("infinity") for vertex in graph_obj.graph}
    distances[start] = 0

    previous = {vertex: None for vertex in graph_obj.graph}

    priority_queue = [(0, start)]
    heapq.heapify(priority_queue)

    visited = set()

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        for neighbor, weight in graph_obj.get_neighbors(current_vertex):
            if neighbor in visited:
                continue

            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def get_path(predecessors_dict: dict[Any, Any], start: Any, end: Any) -> list[Any]:
    """
    Reconstructs the path from start to end using the predecessors dictionary.

    Args:
        predecessors_dict: Dictionary of predecessors
        start: Starting vertex
        end: Ending vertex

    Returns:
        list: List of vertices in the path
    """
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = predecessors_dict[current]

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

    shortest_distances, predecessors = dijkstra_with_heap(graph, start_vertex)

    print("Найкоротші відстані від вершини", start_vertex, "до всіх інших вершин:")
    print("-" * 50)
    for target_vertex in sorted(shortest_distances.keys()):
        if shortest_distances[target_vertex] != float("infinity"):
            path = get_path(predecessors, start_vertex, target_vertex)
            print(
                f"  {start_vertex} -> {target_vertex}: {shortest_distances[target_vertex]:.1f} (шлях: {' -> '.join(path)})"
            )
        else:
            print(f"  {start_vertex} -> {target_vertex}: недосяжна")

    print("\n" + "=" * 50)
