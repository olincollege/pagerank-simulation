from DiscreteFinalMarkovChain import simulateMarkovChain
from TransitionMatrix import calculateTransitionMatrix
import networkx as nx

# Generate a fully complete digraph
digraph = nx.complete_graph(100, create_using=nx.DiGraph)

# Calculate a transition matrix
transitionMatrix = calculateTransitionMatrix(digraph, .85)

numSteps = 5000
numUsers = 100

# Call function
positionHistory = simulateMarkovChain(
    digraph,
    numSteps,
    numUsers,
    transitionMatrix,
    True,
    True
)