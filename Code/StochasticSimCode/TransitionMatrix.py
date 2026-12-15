def calculateTransitionMatrix(digraph, dampingFactor, teleportation):
# Define function to calculate transition matrix for a graph, with option for no teleportation

    # Create initial data holders
    numNodes = len(digraph.nodes())
    transitionMatrix = []

    if teleportation:

        for node in range(numNodes):
            row = []

            # Fill row of proababilites for nodes without any connections
            if digraph.out_degree(node) == 0:
                row = [1 / numNodes for j in range(numNodes)]

            # For nodes with connections, calculate chance and weight by damping factor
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

            transitionMatrix.append(row)

    # Calculate probabilities if no teleportation (same as above)
    else:

        for node in range(numNodes):
            row = []

            if digraph.out_degree(node) == 0:
                row = [0 for j in range(numNodes)]

            else:
                for destination in range(numNodes):
                    if digraph.has_edge(node, destination):
                        probability = 1 / digraph.out_degree(node)
                    else:
                        probability = 0

                    row.append(probability)

            transitionMatrix.append(row)

    return transitionMatrix