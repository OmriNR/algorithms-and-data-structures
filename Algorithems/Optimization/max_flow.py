from docutils.io import InputError

from DataStructures.graph import Graph
from Algorithems.GraphsAlgorithms.graph_search import find_augmenting_path

def ford_fulkerson(graph: Graph, s: int, t: int) -> Graph:

    if not graph.directed:
        raise ValueError("Ford-Fulkerson works only with a directed graph")

    residual = Graph(graph.n, directed=True)
    for u, v, w in graph.edges:
        residual.add_edge(u,v,w)

    for u, v, _ in graph.edges:
        if not residual.has_edge(v, u):
            residual.add_edge(v, u, 0)

    path = find_augmenting_path(residual, s, t)
    while path is not None:
        c = min(w for _, _, w in path)
        for u, v, _ in path:
            residual.add_edge(u, v, residual.weight(u, v) - c)
            residual.add_edge(v, u, residual.weight(v, u) + c)
        path = find_augmenting_path(residual, s, t)

    max_flow = Graph(graph.n, directed=True)
    for u,v,w in graph.edges:
        max_flow.add_edge(u, v, max(0, w - residual.weight(u,v)))

    return max_flow