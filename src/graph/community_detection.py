import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities


def detect_communities(G):
    communities = greedy_modularity_communities(G)

    return [
        [int(node) for node in community]
        for community in communities
        if len(community) > 2
    ]
