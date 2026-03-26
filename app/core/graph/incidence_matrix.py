from app.core.graph.bfs import parse_adjacency_list


def build_incidence_matrix(text: str) -> str:
    graph = parse_adjacency_list(text)

    vertices = sorted(graph.keys())
    edges: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()

    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            edge = tuple(sorted((vertex, neighbor)))
            if edge in seen:
                continue
            seen.add(edge)
            edges.append(edge)

    if not edges:
        return "Ребра не найдены"

    matrix = [[0 for _ in range(len(edges))] for _ in range(len(vertices))]
    vertex_index = {v: i for i, v in enumerate(vertices)}

    for col, (u, v) in enumerate(edges):
        matrix[vertex_index[u]][col] = 1
        matrix[vertex_index[v]][col] = 1

    header = ["   "] + [f"e{idx+1}({u}-{v})" for idx, (u, v) in enumerate(edges)]
    lines = [" ".join(header)]

    for i, vertex in enumerate(vertices):
        row_values = " ".join(str(matrix[i][j]) for j in range(len(edges)))
        lines.append(f"{vertex:>3} {row_values}")

    return "\n".join(lines)
