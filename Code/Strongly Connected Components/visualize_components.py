"""
Contains a function to visualize a directed graph and its strongly connected components,
given the graph's adjacency matrix and its strongly connected components. Also contains
a main function that runs the visualization function using Google Matrices with and
without teleportation.
"""

from kosaraju import find_components
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

def main():
    """
    Builds a Google Matrix, uses Kosaraju's Algorithm to find strongly connected components,
    and uses networkx to visualize the graph. Does this for graphs with and without teleportation.
    Saves results in graphics folder.
    """
    # Creates an adjacency matrix for the larger graph used in the sldieshow
    google = np.array([[0, 1, 0, 0, 0, 0, 0, 0],
                       [1, 0, 1, 0, 0, 0, 0, 0],
                       [1, 0, 0, 0, 1, 0, 0, 0],
                       [1, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 1, 0],
                       [0, 0, 0, 0, 0, 1, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0]])

    # divide by column sums to preserve stochasticity and evenly divide PageRank
    col_sums = google.sum(axis=0)
    col_sums[col_sums == 0] = 1
    google = np.divide(google, col_sums)

    # create teleportation matrix and define damping constant value
    Hn = np.ones(google.shape)/len(google)
    alpha = 0.85

    # create the equivalent of the Google Matrix with teleportation
    google_tp = alpha*google + (1-alpha)*Hn

    # find the connected components of the raw Google Matrix and print to the console
    components = find_components(google)
    print(components)

    # find the connected components of the Google Matrix with teleportation and print to the console
    components_tp = find_components(google_tp)
    print(components_tp)

    # visualize the graphs and their connected components, and save figures to graphics folder
    visualize_components(google, components, "../graphics/components.png", "Internet Without Teleportation")
    visualize_components(google_tp, components_tp, "../graphics/components_tp.png", "Internet With Teleportation")


def visualize_components(adjacency, components, path, title="Internet"):
    """
    Visualize a directed graph from its adjacency matrix, and show each of its connected components
    using different colors. Uses the networkx library for visualization, and labels nodes with letters.

    Args:
        adjacency (np.ndarray): square adjacency matrix of the graph being searched. Can be weighted

        components (list): each list element is a list of >0 integers, where each integer is the index of a node
        represented in the adjacency matrix. Each list contains a strongly connected component

        path (str): path where visualization file will be saved

        title (str): the title to be shown on the figure
    """
    # creates a directed networkx graph from the adjacency matrix, apply labels, and show edges
    G = nx.from_numpy_array(adjacency, parallel_edges=True, create_using=nx.MultiDiGraph())
    labels = {n: chr(n + ord('A')) for n in range(len(adjacency))}
    G = nx.relabel_nodes(G, labels)
    G.edges(data=True)

    # assign a color to each node based on which strongly connected component the node falls in
    colors = np.zeros(len(adjacency))
    for num, component in enumerate(components):
        for node in component:
            colors[node] = num

    # visualize the figure with matplotlib and save to the specified path
    plt.figure()
    plt.title(title)
    nx.draw_circular(G, node_color=colors, node_size=500, with_labels=True)
    plt.savefig(path)


if __name__ == "__main__":
    main()