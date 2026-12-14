"""
Contains function to perform Kosaraju's Algorithm and find the connected components in a graph,
and a helper function to perform depth-first searches.
"""

import numpy as np

def find_components(adjacency):
    """
    Searches through a graph to find all strongly connected components using Kosaraju's algorithm.
    Starts by removing nodes that have no edges coming to or from them,
    then performs depth-first searches until all points have been visited while adding visited
    points to a stack in reverse order after each search.
    Once all points have been visited, transposes the graph and performs depth-first searches in
    stack order until all points have been revisited. After each search, add all visited points
    to the list of connected components.
    Finishes in O(V+E) time and with O(V+E) space.

    Args:
        adjacency (np.ndarray): Square adjacency matrix of the graph being searched. Can be weighted.
    
    Returns:
        list: each list element is a list of >0 integers, where each integer is the index of a node
        represented in the adjacency matrix. Each list contains a strongly connected component.
    """
    # removes nodes with no edges coming to or from them
    isolated = set(np.where(adjacency.sum(axis=0) == 0)[0]).union(set(np.where(adjacency.sum(axis=1) == 0)[0]))
    visited = {int(node) for node in isolated}

    # creates an empty stack where points will be stored
    stack = []

    # continue performing depth-first searches until all points have been visited, and do not visit
    # the same point twice.
    while len(visited) < len(adjacency):
        path = depth_first_search(adjacency, visited)
        # After a search, add points to stack in reverse order of the path
        stack += path[::-1]
        visited.update(set(path))

    # empty the set of visited nodes and transpose the matrix
    visited = set()
    trans = adjacency.transpose()

    # begin keeping track of strongly connected components, starting with isolated nodes
    components = [[int(node)] for node in isolated]

    # continue performing depth-first searches through all elements in the stack until the stack
    # is empty, which means all points that aren't isolated will be visited.
    while len(stack) > 0:
        path = depth_first_search(trans, visited, stack.pop())
        if len(path) > 0:
            components.append(path)
            visited.update(set(path))

    # return the list of lists, in which each list is a connected component
    return components


def depth_first_search(adjacency, visited, node=-1):
    """
    Performs a depth-first search, and continues visiting adjacent nodes until a node has no edges
    leading to other nodes that have not already been visited.

    Args:
        adjacency (np.ndarray): Square adjacency matrix of the graph being searched. Can be weighted.

        visited (set): set of integers representing all nodes that have already been visited, which
        should not be visited during the depth-first search.

        node (int): index of node from which to start the depth-first search.
    
    Returns:
        list: list of nodes visited during the depth-first search, in order of visit.
    """
    # Create a list of adjacent nodes that could potentially be visited
    options = []
    if node == -1:
        # if starting with an unspecified node, set possible options to every node that has
        # not yet been visited
        options = list(set(range(len(adjacency))) - visited)
    else:
        # if starting with a specific node and the node has been visited, return an empty path
        if node in visited:
            return []
        # otherwise, set the selected node as the only option
        options = [node]

    # create an empty path
    path = []

    # continue searching through graph until there are no more adjacent unvisited nodes to visit
    while len(options) > 0:
        # start searching from the first option, and empty the list
        idx = options[0]
        options = []

        # add the current node to the path, and to the list of visited nodes
        path.append(int(idx))
        visited.add(idx)

        # add each node adjacent to the current node (with an edge weight not equal to 0)
        # to a list of all adjacent nodes
        adjacent = adjacency[:,idx].nonzero()[0]
        # if an adjacent node has not been visited, add it to the options for the next visit
        for adj_node in adjacent:
            if adj_node not in visited:
                options.append(adj_node)

    # return the path taken on the depth-first search as a list
    return path