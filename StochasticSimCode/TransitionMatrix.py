def calculateTransitionMatrix(digraph, dampingFactor, teleportation):

    numNodes = len(digraph.nodes())
    transitionMatrix = []

    if teleportation:

        for node in range(numNodes):
            row = []

            if digraph.out_degree(node) == 0:
                row = [1 / numNodes for j in range(numNodes)]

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

    else:  # This must align with "if teleportation"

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