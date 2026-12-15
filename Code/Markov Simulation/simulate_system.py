"""
Contains functions for modeling PageRank as a Markov Chain that will eventually converge to a value.
Models both the larger and smaller graphs shown in the slideshow, and saves plots
"""

import numpy as np
from matplotlib import pyplot as plt

def main():
    """
    Creates Google Matrices for large and small internets, models with Markov Chains,
    and saves figures showing the convergence of each site's PageRank with teleportation.
    """
    # creates unweighted adjacency matrix for large graph
    adjacencies = np.array([[0, 1, 0, 0, 0, 0, 0, 0],
                       [1, 0, 1, 0, 0, 0, 0, 0],
                       [1, 0, 0, 0, 1, 0, 0, 0],
                       [1, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 1, 0],
                       [0, 0, 0, 0, 0, 1, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0]])

    # creates unweighted adjacency matrix for small graph
    adjacencies_small = np.array([[0, 0, 1],
                                  [1, 0, 0],
                                  [1, 1, 0]])

    # set damping constant and labels for sites
    alpha = 0.85
    labels = ["A", "B", "C", "D", "E", "F", "H", "J"]
    labels_small = ["A", "B", "C"]

    # create google matrices from adjacency matrices with specified alpha value
    google = make_google_matrix(adjacencies, alpha)
    google_small = make_google_matrix(adjacencies_small, alpha)

    # run Markov Chain simulation for both google matrices over 30 timesteps
    pageranks = run_markov_chain(google, 30)
    pageranks_small = run_markov_chain(google_small, 30)

    print(pageranks[:,pageranks.shape[1]-1])
    print(pageranks_small[:,pageranks_small.shape[1]-1])

    # create and save a figure showing the simulation of the larger graph
    plt.figure()
    for i in range(len(google)):
        plt.plot(pageranks[i,:], label=labels[i])
    plt.legend(labels, loc=1)
    plt.xlabel('Iteration')
    plt.ylabel('PageRank')
    plt.title(f'PageRank Markov Chain at alpha={alpha}')
    plt.savefig(f'../Graphics/Markov Simulation/pagerank_sim_{int(alpha*100)}.png')

    # create and save a figure showing the simulation of the smaller graph
    plt.figure()
    for i in range(len(google_small)):
        plt.plot(pageranks_small[i,:], label=labels_small[i])
    plt.legend(labels_small, loc=1)
    plt.xlabel('Iteration')
    plt.ylabel('PageRank')
    plt.title(f'PageRank Markov Chain at alpha={alpha}')
    plt.savefig(f'../Graphics/Markov Simulation/pagerank_sim_{int(alpha*100)}_small.png')


def make_google_matrix(adjacencies, alpha=0.85):
    """
    Converts an unweighted adjacency matrix to a weighted Google Matrix, and applies
    teleportation according to the damping ratio. If alpha < 1, Perron-Frobenius will
    be applicable, and we can be sure that the Markov Chain simulation will converge.

    Args:
        adjacencies (np.ndarray): Square adjacency matrix of the graph being searched. Can be weighted.

        alpha (float): Decimal value between 0 and 1, inclusive. 0 means that each user is guaranteed
        to teleport (initial edges don't matter), 1 means that teleportation is not applied, and a
        value between means that teleportation is applicable but not dominant. A typical value is 0.85.
    
    Returns:
        np.ndarray: The Google Matrix, of the same dimensions of the adjacency matrix, but guaranteed
        to be stochastic, and also positive when alpha < 1.
    """
    # check for valid alpha value, and raise an error otherwise
    if alpha < 0 or alpha > 1:
        raise ValueError("Enter an alpha value between 0 and 1 (inclusive)")

    # calculate the sums of each column, and divide the weights in each column by those sums.
    # This ensures the initial Google Matrix is stochastic.
    col_sums = adjacencies.sum(axis=0)
    col_sums[col_sums == 0] = 1
    google = np.divide(adjacencies, col_sums)

    # create the teleportation matrix of the same dimensions as the adjacency matrix
    Hn = np.ones(google.shape)/len(google)

    # calculate the final Google Matrix, with teleportation
    google_tp = alpha*google + (1-alpha)*Hn

    # if a node originally had no edges coming from it, the column was not stochastic,
    # so guarantee teleportation from that node as if alpha=0 to make it stochastic
    google_tp[:,google.sum(axis=0) == 0] = 1/len(google)

    # return the final positive, stochastic matrix with teleportation
    return google_tp


def run_markov_chain(google, iterations=100):
    """
    Run a simulation of user transfer between sites using a Markov Chain with the Google Matrix
    acting as the transition matrix for a specified number of iterations. If the Google Matrix
    is positive and stochastic, the simulation is guaranteed to converge at some point, but it
    is not guaranteed to be within the specified number of iterations.

    Args:
        google (np.ndarray): Square Google Matrix of the graph being searched. Acts as transition matrix.

        iterations (int): Number of iterations the simulation will run for. A larger value increases
        the chance of convergence within the interval.
    
    Returns:
        np.ndarray: matrix with one row per node and one column per iteration, with one extra
        at the beginning for the initial values. The columns show each iteration in sequential
        order, and the rows are in order of index in the Google Matrix.
    """
    # Create an empty matrix in which to store the PageRanks
    pageranks = np.zeros((len(google), iterations+1))

    # Assign initial values to the first column, which are equal PageRanks for each page (sums to 1).
    pageranks[:,0] = 1/len(google)

    # For each iteration, multiply the transition matrix by the most recently calculated values.
    # Save each new set of values in a new column.
    for i in range(iterations):
        pageranks[:,i+1] = np.matmul(google, pageranks[:,i])

    # return the matrix containing all PageRank values at each timestep
    return pageranks


if __name__ == "__main__":
    main()