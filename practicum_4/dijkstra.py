from pathlib import Path
from queue import PriorityQueue
from typing import Any
from abc import ABC, abstractmethod

import numpy as np
import networkx as nx

from practicum_4.dfs import GraphTraversal 
from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class DijkstraAlgorithm(GraphTraversal):
    def __init__(self, G: AnyNxGraph) -> None:
        self.shortest_paths: dict[Any, list[Any]] = {}
        super().__init__(G)

    def previsit(self, node: Any, **params) -> None:
        """List of params:
        * path: list[Any] (path from the initial node to the given node)
        """
        self.shortest_paths[node] = params["path"]

    def postvisit(self, node: Any, **params) -> None:
        pass

    def run(self, node: Any) -> None:

        def run(self, node: Any) -> None:
            G: AnyNxGraph = self.G
            source: Any = node

            if source not in G:
                return

            dist: dict[Any, float] = {v: float("inf") for v in G.nodes()}
            prev: dict[Any, Any | None] = {v: None for v in G.nodes()}

            dist[source] = 0.0

            visited: set[Any] = set()

            pq: PriorityQueue[tuple[float, Any]] = PriorityQueue()
            pq.put((0.0, source))

            while not pq.empty():
                cur_dist, v = pq.get()

                if v in visited:
                    continue
                visited.add(v)

                path: list[Any] = []
                cur: Any | None = v
                while cur is not None:
                    path.append(cur)
                    cur = prev[cur]
                path.reverse()

                self.previsit(v, path=path)

                for u, edge_data in G[v].items():
                    w = float(edge_data.get("weight", 1.0))
                    new_dist = cur_dist + w
                    if new_dist < dist[u]:
                        dist[u] = new_dist
                        prev[u] = v
                        pq.put((new_dist, u))

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_weighted_graph_9_nodes.edgelist",
        create_using=nx.Graph
    )
    plot_graph(G)

    sp = DijkstraAlgorithm(G)
    sp.run("0")

    test_node = "5"
    shortest_path_edges = [
        (sp.shortest_paths[test_node][i], sp.shortest_paths[test_node][i + 1])
        for i in range(len(sp.shortest_paths[test_node]) - 1)
    ]
    plot_graph(G, highlighted_edges=shortest_path_edges)

