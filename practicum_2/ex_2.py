import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors

def estimate_connectivity_probability(n, p, n_trials):
    is_connected = np.zeros((n_trials,), dtype=np.int_)
    for i in range(n_trials):
        G = nx.erdos_renyi_graph(n=n, p=p)
        is_connected[i] = nx.is_connected(G)
    return np.mean(is_connected)

def plot_percolation_curve(n):
    num = 50
    p = np.linspace(0, 1, num)
    connectivity_probabilities = np.zeros_like(p, dtype=np.float64)
    n_trials = 1000
    for i in range(len(p)):
        connectivity_probabilities[i] = estimate_connectivity_probability(n=n, p=p[i], n_trials=n_trials)
    fig, ax = plt.subplots(1, 1, figsize=(6, 4))
    ax.plot(p, connectivity_probabilities, "o--")
    ax.set_xlabel(r"p", fontsize=12)
    ax.set_ylabel(r"perc_prob", fontsize=12)
    ax.grid()
    fig.tight_layout()

plot_percolation_curve(10)
plt.show()











