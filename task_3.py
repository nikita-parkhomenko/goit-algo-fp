import heapq


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри з використанням бінарної купи (min-heap).
    graph — словник суміжності: {вершина: [(сусід, вага), ...]}
    start — початкова вершина
    Повертає словник відстаней від start до всіх інших вершин.
    """
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0

    heap = [(0, start)]

    while heap:
        current_dist, current_vertex = heapq.heappop(heap)

        if current_dist > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances


# Створення графа

graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
    "D": [("B", 5), ("C", 8), ("E", 2)],
    "E": [("C", 10), ("D", 2)],
}

# Запуск та виведення результатів

start = "A"
distances = dijkstra(graph, start)

print(f"Найкоротші відстані від вершини '{start}':")
for vertex, dist in sorted(distances.items()):
    print(f"  {start} -> {vertex}: {dist}")
