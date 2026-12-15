import networkx as nx
import matplotlib.animation
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
import numpy as np
import random
from itertools import chain
from collections import Counter

def simulateMarkovChain(digraph, numSteps, numUsers, transitionMatrix, visualizeAnimation, visualizeGraph):
# Define function to simulate a set number of users across a set graph for a set number of steps
# by treating users as individuals traversing the graph with the transition matrix determining next node
# with options to display an animation and graph of fractional time spent

    # Pre-make array of zeroes for position histories
    positionHistory = [[0 for j in range(numSteps+1)] for i in range(numUsers)]

    # Make list of zeroes to hold all nodes
    nodesList = list(range(0, len(transitionMatrix[0])))

    # Pre-fill initPositions with random starting positions for the users
    initPositions = [
        random.randint(0, len(nodesList) - 1)
        for i in range(numUsers)
    ]

    # Set initial positions from initPositions
    for i in range(numUsers):
        positionHistory[i][0] = initPositions[i]

    # For every step, for every node, choose a random node to go next to using the transition matrix and current position
    for j in range(numSteps):
        for i in range(numUsers):
            currNode = positionHistory[i][j]
            possibleMoves = transitionMatrix[currNode]
            if sum(possibleMoves) == 0:
                nextNode = currNode  # Stay at the current node
            else:
                nextNode = random.choices(nodesList, weights=possibleMoves, k=1)[0]
            positionHistory[i][j+1] = nextNode

    # Call animator
    if visualizeAnimation:
        visualizeAnim(digraph, positionHistory, numUsers, numSteps)

    # Call plotter
    if visualizeGraph:
        visualizeGrh(positionHistory, numSteps, numUsers, len(transitionMatrix[0]))

    return positionHistory

def visualizeAnim(digraph, positionHistory, numUsers, numSteps):
# Define function to create animation of simulation

    # Define coordinates of all nodes on graph
    nodeCoords = nx.spring_layout(digraph)

    # Create plot variables
    fig, ax = plt.subplots()

    # Draw graph nodes and edges with the calculated coordinates
    nx.draw_networkx(digraph, pos=nodeCoords, arrows=True, with_labels=True, ax=ax)

    # Define initial position vector
    initCoords = np.array([nodeCoords[0] for j in range(numUsers)])

    # Make colormap
    colors = plt.get_cmap("tab20")(np.linspace(0, 1, numUsers))

    # Make scatter variable to update every frame with user positions
    userDots = ax.scatter(
        initCoords[:, 0],
        initCoords[:, 1],
        c=colors,
        s=100,
        zorder=5
    )

    # Function to update animation given a frame (step) to update to
    def updateAnimation(frame):
        # Find all nodes the users are at this step
        nodeList = [0 for node in range(numUsers)]
        for node in range(numUsers):
            nodeList[node] = positionHistory[node][frame]

        #Find coordinates for all users given thier nodes, update scatter variable, and return coords list
        coordsList = []
        for node in nodeList:
            coordsList.append(nodeCoords[node])
        userDots.set_offsets(coordsList)
        return (userDots,)

    # Call animation function to generate animation
    anim = matplotlib.animation.FuncAnimation(
        fig,
        updateAnimation,
        frames=range(numSteps + 1),
        interval=100,
        blit=False,
        repeat=False
    )

    # Uncomment to save GIF
    # anim.save("UserGIFNoTP.gif", writer=PillowWriter(fps=20))

    # Display
    plt.show()

def visualizeGrh(positionHistory, numSteps, numUsers, numNodes):
# Define function to visualize share of time spent on nodes by users

    # Calculate total time spent on all nodes by users
    total_user_time = numUsers * numSteps

    # Setup counting function
    count = Counter(chain.from_iterable(positionHistory))

    # For each node, calculate the total share of user-time it has
    node_time = [0.0 for i in range(numNodes)]
    for node in range(numNodes):
        node_time[node] = float(count[node]) / float(total_user_time)

    # Plot nodes vs time spent on nodes
    plt.bar(list(range(numNodes)), node_time)
    plt.title("Share of User Time per Node")
    plt.xlabel("Node Number")
    plt.ylabel("Share of Total Time as Percent")
    plt.grid(True)
    plt.show()
