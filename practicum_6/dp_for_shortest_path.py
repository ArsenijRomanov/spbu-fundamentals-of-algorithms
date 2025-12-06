from pathlib import Path
from typing import Any

import networkx as nx
import numpy as np

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class DpAlgorithmForShortestPath:
    """
    Shortest path algorithm for directed acyclic graphs.
    """ 
    def __init__(self, G: nx.DiGraph) -> None:
        self.G: nx.DiGraph = G
        self.dist: dict[Any, float] = {}
        self.prev: dict[Any, Any | None] = {}
        self.shortest_paths: dict[Any, set[tuple[Any, Any]]] = {}

        pass

    def run(self, node: Any) -> None:

        G = self.G
        source = node

        dist: dict[Any, float] = {v: float("inf") for v in G.nodes()}
        prev: dict[Any, Any | None] = {v: None for v in G.nodes()}

        if source not in G:
            self.dist = dist
            self.prev = prev
            self.shortest_paths = {}
            return

        dist[source] = 0.0

        topo_order = list(nx.topological_sort(G))

        for u in topo_order:
            if dist[u] == float("inf"):
                continue
            for v, data in G[u].items():
                w = float(data.get("weight", 1.0))
                cand = dist[u] + w
                if cand < dist[v]:
                    dist[v] = cand
                    prev[v] = u

        self.dist = dist
        self.prev = prev

        shortest_paths: dict[Any, set[tuple[Any, Any]]] = {}
        for v in G.nodes():
            if v == source:
                continue
            if dist[v] == float("inf"):
                continue

            path_nodes: list[Any] = []
            cur: Any | None = v
            while cur is not None:
                path_nodes.append(cur)
                cur = prev[cur]
            path_nodes.reverse()

            edges: set[tuple[Any, Any]] = set()
            for i in range(len(path_nodes) - 1):
                edges.add((path_nodes[i], path_nodes[i + 1]))

            shortest_paths[v] = edges

        self.shortest_paths = shortest_paths

        pass


class DpAlgorithmForShortestReliablePath:
    """
    Shortest path algorithm for directed acyclic graphs with additional
    constraint: the path cannot contain more than k edges
    """ 
    def __init__(self, G: nx.DiGraph, k: int) -> None:
        self.G: nx.DiGraph = G
        self.k: int = k
        self.dist: dict[Any, list[float]] = {}
        self.shortest_paths: dict[Any, list[set[tuple[Any, Any]]]] = {}

        pass

    def run(self, node: Any) -> None:

        G = self.G
        source = node
        k = self.k

        dist: dict[Any, list[float]] = {}
        paths: dict[Any, list[set[tuple[Any, Any]]]] = {}

        for v in G.nodes():
            dist[v] = [float("inf")] * (k + 1)
            paths[v] = [set() for _ in range(k + 1)]

        if source not in G:
            self.dist = dist
            self.shortest_paths = paths
            return

        dist[source][0] = 0.0
        paths[source][0] = set()

        topo_order = list(nx.topological_sort(G))

        for i in range(1, k + 1):
            for u in topo_order:
                if dist[u][i - 1] == float("inf"):
                    continue
                for v, data in G[u].items():
                    w = float(data.get("weight", 1.0))
                    cand = dist[u][i - 1] + w
                    if cand < dist[v][i]:
                        dist[v][i] = cand
                        paths[v][i] = paths[u][i - 1] | {(u, v)}

        self.dist = dist
        self.shortest_paths = paths

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_6") / "simple_weighted_graph_9_nodes.edgelist",
        create_using=nx.DiGraph
    )
    plot_graph(G)

    # Run DP algorithm for shortest path
    dp = DpAlgorithmForShortestPath(G)
    dp.run(node="0")
    plot_graph(G, highlighted_edges=list(dp.shortest_paths["5"]))

    # Run DP algorithm for the shortest reliable path
    # (at most 3 edges)
    dp = DpAlgorithmForShortestReliablePath(G, k=3)
    dp.run(node="0")
    plot_graph(G, highlighted_edges=list(dp.shortest_paths["5"][2]))
    plot_graph(G, highlighted_edges=list(dp.shortest_paths["5"][3]))

