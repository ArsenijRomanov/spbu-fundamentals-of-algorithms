from pathlib import Path
from typing import Any

import networkx as nx
import numpy as np
import math

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class DpAlgorithmForTravellingSalesmanProblem:
    """
    This algorithm finds the optimal path of a salesman
    visiting all nodes of a graph exactly once and 
    returning to the starting node.
    """ 
    def __init__(self, G: nx.DiGraph) -> None:

        self.G: AnyNxGraph = G

        pass

    def run(self, node: Any) -> tuple[int, set[tuple[Any, Any]]]:

        G = self.G
        start = node

        nodes = list(G.nodes())
        n = len(nodes)
        if n == 0 or start not in G:
            return math.inf, set()

        idx = {v: i for i, v in enumerate(nodes)}
        s_idx = idx[start]

        others = [v for v in nodes if v != start]
        m = len(others)

        if m == 0:
            return 0.0, set()

        def w(u: Any, v: Any) -> float:
            if G.has_edge(u, v):
                return float(G[u][v].get("weight", 1.0))
            if G.has_edge(v, u):
                return float(G[v][u].get("weight", 1.0))
            return math.inf

        size = 1 << m
        dp = [[math.inf] * m for _ in range(size)]
        parent: list[list[int | None]] = [[None] * m for _ in range(size)]

        for j in range(m):
            cost = w(start, others[j])
            mask = 1 << j
            dp[mask][j] = cost
            parent[mask][j] = None

        for mask in range(size):
            for j in range(m):
                if not (mask & (1 << j)):
                    continue
                cur_cost = dp[mask][j]
                if cur_cost == math.inf:
                    continue
                for k in range(m):
                    if mask & (1 << k):
                        continue
                    new_mask = mask | (1 << k)
                    cost = cur_cost + w(others[j], others[k])
                    if cost < dp[new_mask][k]:
                        dp[new_mask][k] = cost
                        parent[new_mask][k] = j

        full_mask = (1 << m) - 1
        best_cost = math.inf
        last_idx: int | None = None

        for j in range(m):
            tour_cost = dp[full_mask][j] + w(others[j], start)
            if tour_cost < best_cost:
                best_cost = tour_cost
                last_idx = j

        if last_idx is None or best_cost == math.inf:
            return math.inf, set()

        mask = full_mask
        j = last_idx
        path_mid: list[Any] = [others[j]]

        while parent[mask][j] is not None:
            p = parent[mask][j]
            mask = mask & ~(1 << j)
            j = p
            path_mid.append(others[j])

        path_mid.reverse()
        full_path_nodes: list[Any] = [start] + path_mid + [start]

        edges: set[tuple[Any, Any]] = set()
        for i in range(len(full_path_nodes) - 1):
            u = full_path_nodes[i]
            v = full_path_nodes[i + 1]
            edges.add((u, v))

        return best_cost, edges

        pass


if __name__ == "__main__":
    G = nx.read_edgelist(
        Path("practicum_6") / "simple_weighted_graph_5_nodes.edgelist",
        create_using=nx.Graph
    )
    plot_graph(G)

    dp = DpAlgorithmForTravellingSalesmanProblem(G)
    min_dist, optimal_path = dp.run(node="A")
    plot_graph(G, highlighted_edges=list(optimal_path))

