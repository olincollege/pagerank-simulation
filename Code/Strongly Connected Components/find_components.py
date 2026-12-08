import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

def find_components(adjacency):
    """
    Finds all strongly-connected components in the graph using Kosaraju's algorithm
    """
    isolated = set(np.where(adjacency.sum(axis=0) == 0)[0]).union(set(np.where(adjacency.sum(axis=1) == 0)[0]))

    stack = []
    visited = {int(node) for node in isolated}

    while len(visited) < len(adjacency):
        path = depth_first_search(adjacency, visited)
        stack += path[::-1]
        visited.update(set(path))

    visited = set()
    trans = adjacency.transpose()
    components = [[int(node)] for node in isolated]
    while len(stack) > 0:
        path = depth_first_search(trans, visited, stack.pop())
        if len(path) > 0:
            components.append(path)
            visited.update(set(path))

    return components


def depth_first_search(adjacency, visited, node=-1):
    options = []
    if node == -1:
        options = list(set(range(len(adjacency))) - visited)
    else:
        if node in visited:
            return []
        options = [node]

    path = []

    while len(options) > 0:
        idx = options[0]
        options = []

        path.append(int(idx))
        visited.add(idx)

        children = adjacency[:,idx].nonzero()[0]
        for child in children:
            if child not in visited:
                options.append(child)

    return path


def visualize_components(adjacency, components, path, title="Internet"):
    G = nx.from_numpy_array(adjacency, parallel_edges=True, create_using=nx.MultiDiGraph())
    labels = {n: chr(n + ord('A')) for n in range(len(adjacency))}
    G = nx.relabel_nodes(G, labels)
    G.edges(data=True)
    colors = np.zeros(len(adjacency))
    for num, component in enumerate(components):
        for node in component:
            colors[node] = num

    plt.figure()
    plt.title(title)
    nx.draw_circular(G, node_color=colors, node_size=500, with_labels=True)
    plt.savefig(path)


if __name__ == "__main__":
    google = np.array([[0, 1, 0, 0, 0, 0, 0, 0],
                       [1, 0, 1, 0, 0, 0, 0, 0],
                       [1, 0, 0, 0, 1, 0, 0, 0],
                       [1, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 1, 0],
                       [0, 0, 0, 0, 0, 1, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0]])

    col_sums = google.sum(axis=0)
    col_sums[col_sums == 0] = 1
    google = np.divide(google, col_sums)

    Hn = np.ones(google.shape)/len(google)
    alpha = 0.85

    google_tp = alpha*google + (1-alpha)*Hn

    components = find_components(google)
    print(components)

    components_tp = find_components(google_tp)
    print(components_tp)

    visualize_components(google, components, "./graphs/components.png", "Internet Without Teleportation")
    visualize_components(google_tp, components_tp, "./graphs/components_tp.png", "Internet With Teleportation")