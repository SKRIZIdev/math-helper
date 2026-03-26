from app.core.graph.bfs import parse_adjacency_list


def build_adjacency_matrix(text: str) -> str:
    graph = parse_adjacency_list(text)

    vertices = sorted(
        set(graph.keys()) | {n for neighbors in graph.values() for n in neighbors}
    )
    index = {vertex: i for i, vertex in enumerate(vertices)}

    size = len(vertices)
    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            matrix[index[vertex]][index[neighbor]] = 1

    lines = ["  " + " ".join(vertices)]

    for i, vertex in enumerate(vertices):
        row = " ".join(str(matrix[i][j]) for j in range(size))
        lines.append(f"{vertex} {row}")

    return "\n".join(lines)
