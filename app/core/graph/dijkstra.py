import heapq

def parse_weighted_edges(text: str) -> dict[str, list[tuple[str, int]]]:
    graph = {}

    for line in text.strip().splitlines():
        parts = line.strip().split()
        if len(parts) != 3:
            raise ValueError(
                f"Некорректная строка: {line}. Ожидается формат: A B 4"
            )

        u, v, w = parts
        w = int(w)

        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, [])

    return graph

def dijkstra(graph: dict[str, list[tuple[str, int]]], start: str) -> dict[str, int]:
    if start not in graph:
        raise ValueError("Стартовая вершина не найдена в графе")

    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0

    heap = [(0, start)]

    while heap:
        current_dist, vertex = heapq.heappop(heap)

        if current_dist > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return distances

def distances_to_text(distances: dict[str, int], start: str) -> str:
    lines = [
        f"Кратчайшие расстояния от вершины {start}:",
        "Вершина | Расстояние",
        "--------+-----------",
    ]
    for vertex in sorted(distances):
        value = distances[vertex]
        if value == float("inf"):
            value_text = "inf"
        else:
            value_text = str(value)
        lines.append(f"{vertex:>7} | {value_text}")
    return "\n".join(lines)
