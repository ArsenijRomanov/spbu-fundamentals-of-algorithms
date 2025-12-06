import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors


def plot_graph(G, node_weights=None, figsize=(6, 5)):
    fig, ax = plt.subplots(1, 1, figsize=figsize)
    options = dict(
        ax=ax,
        font_size=12,
        node_size=500,
        edgecolors="black",
    )

    if node_weights is not None:
        # Normalize weights to [0; 1] for colormap
        weights = np.array([node_weights.get(node, 0) for node in G.nodes()])
        norm = plt.Normalize(vmin=weights.min(), vmax=weights.max())
        cmap = plt.cm.viridis
        minval = 0.2
        maxval = 1.0
        n = 100
        truncated_cmap = colors.LinearSegmentedColormap.from_list(
            "trunc({n},{a:.2f},{b:.2f})".format(n=cmap.name, a=minval, b=maxval),
            cmap(np.linspace(minval, maxval, n))
        )
        options["node_color"] = [truncated_cmap(norm(w)) for w in weights]
    else:
        options["node_color"] = "white"

    pos = nx.spring_layout(G)
    nx.draw_networkx(G, pos, **options)
    if nx.is_weighted(G):
        labels = {e: G.edges[e]["weight"] for e in G.edges}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    if node_weights is not None:
        sm = plt.cm.ScalarMappable(cmap=truncated_cmap, norm=norm)
        sm.set_array([])
        plt.colorbar(sm)

def create_city_graph(directed=False):
    G = nx.DiGraph() if directed else nx.Graph()
    G.add_nodes_from([
        ("Moscow", dict(population=13.1)),
        ("Saint Petersburg", dict(population=5.6)),
        ("Kazan", dict(population=1.3)),
        ("Novosibirsk", dict(population=1.6)),
    ])
    G.add_edge("Moscow", "Saint Petersburg", distance=712)
    G.add_edge("Moscow", "Kazan", distance=816)
    G.add_edge("Moscow", "Novosibirsk", distance=3356)
    return G

G = create_city_graph(directed=False)
plot_graph(G)

plt.show()
























