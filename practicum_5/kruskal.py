from pathlib import Path
from collections import deque
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph

class DisjointSets:
    def __init__(self) -> None:
        self.parent: dict[Any, Any] = {}
        self.rank: dict[Any, int] = {}

        pass

    def make_set(self, v: Any) -> None:
        """
        Creates a set of a single element
        """

        self.parent[v] = v
        self.rank[v] = 0

        pass

    def find(self, v: Any) -> set[Any]:
        """
        Finds the set containing v without using recursion
        """

        root = v
        while self.parent[root] != root:
            root = self.parent[root]

        while v != root:
            p = self.parent[v]
            self.parent[v] = root
            v = p

        return root

        pass

    def union(self, u: Any, v: Any) -> None:
        """
        Unites the sets containing u and v using union by rank,
        i.e. we hang the smaller tree under the larger one
        """

        ru = self.find(u)
        rv = self.find(v)
        if ru == rv:
            return

        if self.rank[ru] < self.rank[rv]:
            self.parent[ru] = rv
        elif self.rank[ru] > self.rank[rv]:
            self.parent[rv] = ru
        else:
            self.parent[rv] = ru
            self.rank[ru] += 1

        pass
        

class KruskalAlgorithm:
    def __init__(self, G: AnyNxGraph) -> None:
        self.G = G
        self.mst_edges: set[tuple[Any, Any]] = set()

        pass

    def run(self) -> set[tuple[Any, Any]]:

        ds = DisjointSets()
        G = self.G

        for v in G.nodes():
            ds.make_set(v)

        edges = sorted(
            G.edges(data=True),
            key=lambda e: float(e[2].get("weight", 1.0))
        )

        self.mst_edges.clear()

        for u, v, data in edges:
            if ds.find(u) != ds.find(v):
                self.mst_edges.add((u, v))
                ds.union(u, v)
                if len(self.mst_edges) == G.number_of_nodes() - 1:
                    break

        return self.mst_edges

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_4") / "simple_weighted_graph_9_nodes.edgelist",
        create_using=nx.Graph
    )
    plot_graph(G)

    kruskal = KruskalAlgorithm(G)
    kruskal.run()

    plot_graph(G, highlighted_edges=list(kruskal.mst_edges))

