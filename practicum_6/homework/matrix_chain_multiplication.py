from pathlib import Path
from typing import Any, Union

import numpy as np
import networkx as nx

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph


class MatrixChainMultiplication:
    def __init__(self) -> None:

        pass

    def run(
        self,
        matrices: list[dict[str, Union[str, tuple[int, int]]]]
    ) -> tuple[AnyNxGraph, Any]:

        n = len(matrices)
        if n == 0:
            return nx.Graph(), None

        shapes = [m["shape"] for m in matrices]
        p: list[int] = [int(shapes[0][0])]
        for i in range(n):
            rows, cols = shapes[i]
            p.append(int(cols))

        INF = float("inf")
        m = [[0 if i == j else INF for j in range(n)] for i in range(n)]
        s = [[0 for _ in range(n)] for _ in range(n)]

        for chain_len in range(2, n + 1):
            for i in range(0, n - chain_len + 1):
                j = i + chain_len - 1
                m[i][j] = INF
                for k in range(i, j):
                    cost = (
                            m[i][k]
                            + m[k + 1][j]
                            + p[i] * p[k + 1] * p[j + 1]
                    )
                    if cost < m[i][j]:
                        m[i][j] = cost
                        s[i][j] = k

        matmul_tree: AnyNxGraph = nx.Graph()

        def build_tree(i: int, j: int) -> Any:
            if i == j:
                node_id = matrices[i]["matrix_name"]
                matmul_tree.add_node(node_id)
                return node_id
            k = s[i][j]
            left_id = build_tree(i, k)
            right_id = build_tree(k + 1, j)
            node_id = (i, j)
            matmul_tree.add_node(node_id)
            matmul_tree.add_edge(node_id, left_id)
            matmul_tree.add_edge(node_id, right_id)
            return node_id

        root = build_tree(0, n - 1)
        return matmul_tree, root

        pass


if __name__ == "__main__":

    test_matrices = [
        {
            "matrix_name": "A",
            "shape": (2, 3),
        },
        {
            "matrix_name": "B",
            "shape": (3, 10),
        },
        {
            "matrix_name": "C",
            "shape": (10, 20),
        },
        {
            "matrix_name": "D",
            "shape": (20, 3),
        },
    ]

    mcm = MatrixChainMultiplication()
    matmul_tree, root = mcm.run(test_matrices)

    plot_graph(matmul_tree)

