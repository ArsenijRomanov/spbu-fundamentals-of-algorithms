import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors

def count_avg_neighbors_degrees(graph: nx.Graph) -> dict[int, float]:
    node_to_avg = {}
    for node in graph.nodes:
        if graph.degree[node]:
            node_to_avg[node] = np.mean(graph.degree(neighbor) for neighbor in graph.neighbors(node))
    return node_to_avg

