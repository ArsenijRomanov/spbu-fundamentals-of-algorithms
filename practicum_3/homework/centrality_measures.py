import math
from collections import deque
from typing import Any, Protocol
from itertools import combinations, count
from heapq import heappush, heappop

import numpy as np
import networkx as nx

from src.plotting.graphs import plot_graph, plot_network_via_plotly
from src.common import AnyNxGraph 


class CentralityMeasure(Protocol):
    def __call__(self, G: AnyNxGraph) -> dict[Any, float]:
        ...


def closeness_centrality(G: AnyNxGraph) -> dict[Any, float]:
    n = G.number_of_nodes()
    if n == 0:
        return {}

    result: dict[Any, float] = {}

    for v in G.nodes():
        sp = dict(nx.single_source_shortest_path_length(G, v))

        reachable = len(sp)
        totsp = sum(sp.values())

        if totsp > 0.0 and n > 1:
            closeness = (reachable - 1) / totsp
            norm = (reachable - 1) / (n - 1)
            closeness *= norm
        else:
            closeness = 0.0

        result[v] = closeness

    return result


def betweenness_centrality(G: AnyNxGraph) -> dict[Any, float]:
    n = G.number_of_nodes()
    if n == 0:
        return {}

    bet: dict[Any, float] = {v: 0.0 for v in G.nodes()}

    for s in G.nodes():
        S: list[Any] = []
        P: dict[Any, list[Any]] = {v: [] for v in G.nodes()}
        sigma: dict[Any, float] = dict.fromkeys(G.nodes(), 0.0)
        sigma[s] = 1.0
        dist: dict[Any, int] = dict.fromkeys(G.nodes(), -1)
        dist[s] = 0

        Q: deque[Any] = deque([s])
        while Q:
            v = Q.popleft()
            S.append(v)
            for w in G.neighbors(v):
                if dist[w] < 0:
                    dist[w] = dist[v] + 1
                    Q.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]
                    P[w].append(v)

        delta: dict[Any, float] = dict.fromkeys(G.nodes(), 0.0)
        while S:
            w = S.pop()
            if sigma[w] != 0.0:
                coeff = (1.0 + delta[w]) / sigma[w]
                for v in P[w]:
                    delta[v] += sigma[v] * coeff
            if w != s:
                bet[w] += delta[w]

    if n > 2:
        scale = 1.0 / ((n - 1) * (n - 2))
        for v in bet:
            bet[v] *= scale

    return bet


def eigenvector_centrality(G: AnyNxGraph) -> dict[Any, float]:
    """
    Приближённый расчёт eigenvector centrality методом степеней,
    эквивалентный nx.eigenvector_centrality(G) с параметрами по умолчанию:
      - weight=None (игнорируем веса, если есть),
      - max_iter=100,
      - tol=1e-6,
      - normalized=True.
    """
    n = G.number_of_nodes()
    if n == 0:
        return {}

    # начальное приближение: все вершины равны
    x: dict[Any, float] = {v: 1.0 / n for v in G.nodes()}
    max_iter = 100
    tol = 1.0e-6

    for _ in range(max_iter):
        x_last = x
        # новое приближение: умножаем на матрицу смежности (без весов)
        x = {v: 0.0 for v in x_last}

        for v in x_last:
            for w in G.neighbors(v):
                # weight=None: каждое ребро даёт вклад 1 * x_last[v]
                x[w] += x_last[v]

        # нормировка по L2-норме
        norm = math.sqrt(sum(val * val for val in x.values()))
        if norm == 0.0:
            # вырожденный случай (нет рёбер)
            return {v: 0.0 for v in G.nodes()}
        for v in x:
            x[v] /= norm

        # проверка сходимости (как в networkx: сумма абсолютных изменений)
        err = sum(abs(x[v] - x_last[v]) for v in x)
        if err < n * tol:
            break

    return x



def plot_centrality_measure(G: AnyNxGraph, measure: CentralityMeasure) -> None:
    values = measure(G)
    if values is not None:
        plot_graph(G, node_weights=values, figsize=(14, 8), name=measure.__name__)
    else:
        print(f"Implement {measure.__name__}")


if __name__ == "__main__":
    G = nx.karate_club_graph()
    first = eigenvector_centrality(G)
    second = nx.eigenvector_centrality(G)

    print(max(abs(first[v] - second[v]) for v in G.nodes()))

    # plot_centrality_measure(G, closeness_centrality)
    # plot_centrality_measure(G, betweenness_centrality)
    # plot_centrality_measure(G, eigenvector_centrality)

