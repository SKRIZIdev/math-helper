from app.core.graph.adjacency_matrix import build_adjacency_matrix
from app.core.graph.bfs import bfs, parse_adjacency_list
from app.core.graph.dfs import dfs
from app.core.graph.dijkstra import (
    dijkstra,
    distances_to_text,
    parse_weighted_edges,
)
from app.core.graph.incidence_matrix import build_incidence_matrix


class GraphService:
    def run_bfs(self, text: str, start: str) -> str:
        graph = parse_adjacency_list(text)
        order = bfs(graph, start)
        return " -> ".join(order)

    def run_dfs(self, text: str, start: str) -> str:
        graph = parse_adjacency_list(text)
        order = dfs(graph, start)
        return " -> ".join(order)

    def get_adjacency_matrix(self, text: str) -> str:
        return build_adjacency_matrix(text)

    def get_incidence_matrix(self, text: str) -> str:
        return build_incidence_matrix(text)

    def run_dijkstra(self, text: str, start: str) -> str:
        graph = parse_weighted_edges(text)
        distances = dijkstra(graph, start)
        return distances_to_text(distances, start)
