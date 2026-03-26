from collections import deque


def parse_adjacency_list(text: str) -> dict[str, list[str]]:
    """Parse adjacency list written as lines 'A:B,C' into a graph dict."""
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    if not lines:
        raise ValueError("Список смежности пуст")

    graph: dict[str, list[str]] = {}

    for line in lines:
        if ":" not in line:
            raise ValueError(
                f"Некорректная строка '{line}'. Используй формат 'A:B,C'"
            )

        vertex, neighbors_text = line.split(":", 1)
        vertex = vertex.strip()
        if not vertex:
            raise ValueError("Имя вершины не может быть пустым")

        neighbors = [
            n.strip() for n in neighbors_text.split(",") if n.strip()
        ]

        graph[vertex] = neighbors
        # Создаем пустые списки для одиночных вершин, чтобы избежать KeyError
        for neighbor in neighbors:
            graph.setdefault(neighbor, [])

    return graph


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    if start not in graph:
        raise ValueError("Стартовая вершина не найдена в графе")

    visited = set([start])
    order: list[str] = []
    queue: deque[str] = deque([start])

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
