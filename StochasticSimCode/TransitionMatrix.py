def calculateTransitionMatrix(digraph, dampingFactor):

    # Find the number of nodes
    numNodes = len(digraph.nodes())

    # Prepare an empty array
    transitionMatrix = []

    # Iterate over every node
    for node in range(numNodes):
        row = []

        # If a node is unconnected, the probability of reaching it is 1/N where N is the total number of nodes
        if digraph.out_degree(node) == 0:
            row = [1 / numNodes for j in range(numNodes)]

        # Else, calculate the probability of getting to another node accounting for the damping factor
        else:
            for destination in range(numNodes):
                if digraph.has_edge(node, destination):
                    probability = (
                        dampingFactor / digraph.out_degree(node)
                        + (1 - dampingFactor) / numNodes
                    )
                else:
                    probability = (1 - dampingFactor) / numNodes

                row.append(probability)
        
        # Append calculated values to matrix
        transitionMatrix.append(row)

    return transitionMatrix