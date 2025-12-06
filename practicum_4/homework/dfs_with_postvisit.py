from pathlib import Path
from collections import deque
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx

from practicum_4.dfs import GraphTraversal
from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class DfsViaLifoQueueWithPostvisit(GraphTraversal):
    def run(self, node: Any) -> None:
        G: AnyNxGraph = self.G

        if node not in G:
            return

        visited: set[Any] = set()

        visited.add(node)
        self.previsit(node)

        stack: list[tuple[Any, Any]] = [(node, iter(G.neighbors(node)))]

        while stack:
            v, it = stack[-1]
            try:
                w = next(it)
            except StopIteration:
                stack.pop()
                self.postvisit(v)
                continue

            if w not in visited:
                visited.add(w)
                self.previsit(w)
                stack.append((w, iter(G.neighbors(w))))



class DfsViaLifoQueueWithPrinting(DfsViaLifoQueueWithPostvisit):
    def previsit(self, node: Any, **params) -> None:
        print(f"Previsit node {node}")

    def postvisit(self, node: Any, **params) -> None:
        print(f"Postvisit node {node}")


if __name__ == "__main__":
    # Load and plot the graph
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_graph_10_nodes.edgelist",
        create_using=nx.Graph
    )
    # plot_graph(G)

    dfs = DfsViaLifoQueueWithPrinting(G)
    dfs.run(node="0")

