import numpy as np
from matplotlib import pyplot as plt

def main():
    """
    Saves plots relating to PageRank
    """
    adjacencies = np.array([[0, 1, 0, 0, 0, 0, 0, 0],
                       [1, 0, 1, 0, 0, 0, 0, 0],
                       [1, 0, 0, 0, 1, 0, 0, 0],
                       [1, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 1, 0],
                       [0, 0, 0, 0, 0, 1, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0, 0]])
    alpha = 0.85
    labels = ["A", "B", "C", "D", "E", "F", "H", "J"]

    google = make_google_matrix(adjacencies, alpha)

    pageranks = run_markov_chain(google, 100)

    plt.figure()
    for i in range(len(google)):
        plt.plot(pageranks[i,:], label=labels[i])
    plt.legend()
    plt.xlabel('Iteration')
    plt.ylabel('PageRank')
    plt.title(f'PageRank Markov Chain at alpha={alpha}')
    plt.show()


def make_google_matrix(adjacencies, alpha=0.85):
    """
    Convert adjacency matrix to column-stochastic Google matrix with teleporting
    """
    col_sums = adjacencies.sum(axis=0)
    col_sums[col_sums == 0] = 1
    google = np.divide(adjacencies, col_sums)

    Hn = np.ones(google.shape)/len(google)

    google_tp = alpha*google + (1-alpha)*Hn
    google_tp[:,google.sum(axis=0) == 0] = 1/len(google)

    return google_tp


def run_markov_chain(google, iterations=100):
    """
    Save and return iterations of Markov Chain
    """
    pageranks = np.zeros((len(google), iterations+1))
    pageranks[:,0] = 1/len(google)

    for i in range(iterations):
        pageranks[:,i+1] = np.matmul(google, pageranks[:,i])

    return pageranks

if __name__ == "__main__":
    main()