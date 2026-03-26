def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
    if start not in graph:
        raise ValueError("Стартовая вершина не найдена в графе")

    visited = set()
    order = []

    def _dfs(v: str):
        visited.add(v)
        order.append(v)

        for neighbor in graph.get(v, []):
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(start)
    return order