from pathlib import Path
import heapq
from typing import Any
from abc import ABC, abstractmethod

import networkx as nx
import numpy as np

from src.plotting.graphs import plot_graph
from src.common import AnyNxGraph, NDArrayFloat


class HuffmanCoding:
    class _Node:
        __slots__ = ("symbol", "freq", "left", "right")

        def __init__(self, symbol: Any, freq: int, left: "HuffmanCoding._Node" = None,
                     right: "HuffmanCoding._Node" = None) -> None:
            self.symbol = symbol      # None для внутренних узлов, != None для листа
            self.freq = freq
            self.left = left
            self.right = right

        def is_leaf(self) -> bool:
            return self.left is None and self.right is None

    def __init__(self) -> None:
        self._root: HuffmanCoding._Node | None = None
        self._code_map: dict[Any, str] = {}

    def _build_tree(self, sequence: list[Any]) -> None:
        freq: dict[Any, int] = {}
        for sym in sequence:
            freq[sym] = freq.get(sym, 0) + 1

        if not freq:
            self._root = None
            self._code_map = {}
            return

        heap: list[tuple[int, int, HuffmanCoding._Node]] = []
        counter = 0
        for sym, f in freq.items():
            node = HuffmanCoding._Node(symbol=sym, freq=f)
            heapq.heappush(heap, (f, counter, node))
            counter += 1

        while len(heap) > 1:
            f1, _, n1 = heapq.heappop(heap)
            f2, _, n2 = heapq.heappop(heap)
            parent = HuffmanCoding._Node(symbol=None, freq=f1 + f2, left=n1, right=n2)
            heapq.heappush(heap, (parent.freq, counter, parent))
            counter += 1

        self._root = heap[0][2]

        self._code_map = {}

        def dfs(node: HuffmanCoding._Node, prefix: str) -> None:
            if node.is_leaf():
                self._code_map[node.symbol] = prefix or "0"
                return
            if node.left is not None:
                dfs(node.left, prefix + "0")
            if node.right is not None:
                dfs(node.right, prefix + "1")

        dfs(self._root, "")

    def encode(self, sequence: list[Any]) -> str:
        self._build_tree(sequence)
        if not sequence:
            return ""

        bits = "".join(self._code_map[sym] for sym in sequence)
        return bits

    def decode(self, encoded_sequence: str) -> list[Any]:
        if not encoded_sequence or self._root is None:
            return []

        result: list[Any] = []
        node = self._root

        for bit in encoded_sequence:
            if bit == "0":
                node = node.left
            elif bit == "1":
                node = node.right
            else:
                raise ValueError(f"Invalid bit in encoded sequence: {bit!r}")

            if node is None:
                raise ValueError("Encoded sequence does not match current Huffman tree")

            if node.is_leaf():
                result.append(node.symbol)
                node = self._root

        return result


class LossyCompression:
    def __init__(self) -> None:
        self.K: int = 32
        self.bin_edges: NDArrayFloat | None = None
        self.bin_centers: NDArrayFloat | None = None
        self._huffman: HuffmanCoding | None = None

    def _build_quantizer(self, time_series: NDArrayFloat) -> None:
        x_min = float(np.min(time_series))
        x_max = float(np.max(time_series))

        edges = np.linspace(x_min, x_max, self.K + 1)
        self.bin_edges = edges

        centers = (edges[:-1] + edges[1:]) / 2.0
        self.bin_centers = centers

    def compress(self, time_series: NDArrayFloat) -> str:
        if time_series.size == 0:
            self._huffman = HuffmanCoding()
            self.bin_edges = None
            self.bin_centers = None
            return ""

        self._build_quantizer(time_series)
        assert self.bin_edges is not None
        assert self.bin_centers is not None

        inner_edges = self.bin_edges[1:-1]
        indices = np.digitize(time_series, inner_edges, right=False)

        symbols = indices.tolist()

        self._huffman = HuffmanCoding()
        bits = self._huffman.encode(symbols)
        return bits

    def decompress(self, bits: str) -> NDArrayFloat:
        if self._huffman is None or self.bin_centers is None:
            return np.array([], dtype=float)

        if bits == "":
            return np.array([], dtype=float)

        symbols = self._huffman.decode(bits)
        indices = np.array(symbols, dtype=int)

        reconstructed = self.bin_centers[indices]
        return reconstructed.astype(float)


if __name__ == "__main__":
    ts = np.loadtxt("ts_homework_practicum_5.txt")

    compressor = LossyCompression()
    bits = compressor.compress(ts)
    decompressed_ts = compressor.decompress(bits)

    compression_ratio = (len(ts) * 32 * 8) / len(bits) 
    print(f"Compression ratio: {compression_ratio:.2f}")

    compression_loss = np.sqrt(np.mean((ts - decompressed_ts)**2))
    print(f"Compression loss (RMSE): {compression_loss}")

