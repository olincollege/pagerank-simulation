from DiscreteFinalMarkovChain import simulateMarkovChain
from TransitionMatrix import calculateTransitionMatrix
import networkx as nx

# Generate a fully complete digraph
# digraph = nx.complete_graph(100, create_using=nx.DiGraph)

# Generate example graph
exampleGraph = nx.DiGraph()
exampleGraph.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7])
exampleGraph.add_edges_from([(0, 1), (1, 0), (0, 3), (0, 2), (2, 1), (4, 2), (5, 6), (6, 5)])

# Calculate a transition matrix
transitionMatrix = calculateTransitionMatrix(exampleGraph, .85, False)

numSteps = 50
numUsers = 100

# Call function
positionHistory = simulateMarkovChain(
    exampleGraph,
    numSteps,
    numUsers,
    transitionMatrix,
    True,
    True,
)