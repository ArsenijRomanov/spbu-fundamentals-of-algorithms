from pathlib import Path
from typing import Any

import networkx as nx
import numpy as np
import math

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class FloydWarshallAlgorithm:
    """
    This algorithm finds the shortest paths for all the node pairs
    """ 
    def __init__(self, G: nx.DiGraph) -> None:
        self.G: nx.DiGraph = G
        self.dist: dict[tuple[Any, Any], float] = {}
        self.shortest_paths: dict[tuple[Any, Any], set[tuple[Any, Any]]] = {}

        pass

    def run(self, node: Any) -> None:
        G = self.G
        nodes = list(G.nodes())
        n = len(nodes)
        if n == 0:
            self.dist = {}
            self.shortest_paths = {}
            return

        idx = {v: i for i, v in enumerate(nodes)}

        dist = [[math.inf] * n for _ in range(n)]
        next_idx: list[list[int | None]] = [[None] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0.0
            next_idx[i][i] = None

        for u, v, data in G.edges(data=True):
            i, j = idx[u], idx[v]
            w = float(data.get("weight", 1.0))
            if w < dist[i][j]:
                dist[i][j] = w
                next_idx[i][j] = j

        for k in range(n):
            for i in range(n):
                if dist[i][k] == math.inf:
                    continue
                for j in range(n):
                    if dist[k][j] == math.inf:
                        continue
                    alt = dist[i][k] + dist[k][j]
                    if alt < dist[i][j]:
                        dist[i][j] = alt
                        next_idx[i][j] = next_idx[i][k]

        dist_dict: dict[tuple[Any, Any], float] = {}
        paths_dict: dict[tuple[Any, Any], set[tuple[Any, Any]]] = {}

        for i, u in enumerate(nodes):
            for j, v in enumerate(nodes):
                dist_dict[(u, v)] = dist[i][j]

                edges: set[tuple[Any, Any]] = set()
                if i == j or dist[i][j] == math.inf or next_idx[i][j] is None:
                    # путь отсутствует или это путь в саму себя без рёбер
                    paths_dict[(u, v)] = edges
                    continue

                path_nodes: list[Any] = [u]
                cur_idx = i
                while cur_idx != j:
                    next_j = next_idx[cur_idx][j]
                    if next_j is None:
                        # нет пути
                        path_nodes = []
                        break
                    path_nodes.append(nodes[next_j])
                    cur_idx = next_j

                if path_nodes and len(path_nodes) > 1:
                    for t in range(len(path_nodes) - 1):
                        edges.add((path_nodes[t], path_nodes[t + 1]))

                paths_dict[(u, v)] = edges

        self.dist = dist_dict
        self.shortest_paths = paths_dict

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_weighted_graph_9_nodes.edgelist",
        create_using=nx.DiGraph
    )
    plot_graph(G)

    fw = FloydWarshallAlgorithm(G)
    fw.run(node="0")
    plot_graph(G, highlighted_edges=list(fw.shortest_paths[("0", "5")]))

