from pathlib import Path
import heapq
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx
import numpy as np

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class PrimAlgorithm:
    def __init__(self, G: AnyNxGraph) -> None:
        self.G = G
        self.mst_edges: set[tuple[Any, Any]] = set()

    pass

    def run(self, node: Any) -> None:

        G = self.G
        if node not in G:
            self.mst_edges = set()
            return self.mst_edges

        self.mst_edges = set()
        visited: set[Any] = set()
        start = node

        visited.add(start)

        heap: list[tuple[float, Any, Any]] = []
        for v, data in G[start].items():
            w = float(data.get("weight", 1.0))
            heapq.heappush(heap, (w, start, v))

        while heap and len(visited) < G.number_of_nodes():
            w, u, v = heapq.heappop(heap)
            if v in visited:
                continue

            self.mst_edges.add((u, v))
            visited.add(v)

            for to, data in G[v].items():
                if to not in visited:
                    wt = float(data.get("weight", 1.0))
                    heapq.heappush(heap, (wt, v, to))

        return self.mst_edges

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_weighted_graph_9_nodes.edgelist",
        create_using=nx.Graph
    )
    plot_graph(G)

    prim = PrimAlgorithm(G)
    mst_edges = prim.run(node="0")

    plot_graph(G, highlighted_edges=list(prim.mst_edges))

