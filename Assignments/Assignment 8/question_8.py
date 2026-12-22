from DataStructures.graph import Graph
from Algorithems.GraphsAlgorithms.graph_search import find_augmenting_path

def find_max_flow_after_increase(graph: Graph, max_flow: Graph, s: int, t: int, e: tuple[int, int]):
    if not graph.directed:
        raise ValueError("The method works only on a directed graph")

    residual = Graph(graph.n, directed=True)
    for u,v,w in graph.edges:
        cap = w + 1 if (u,v) == e else w
        f = max_flow.weight(u,v)
        residual.add_edge(u,v,cap - f)

    for u, v, _ in graph.edges:
        if not residual.has_edge(v, u):
            residual.add_edge(v, u , max_flow.weight(u, v))

    path = find_augmenting_path(residual, s, t)
    if path is not None:
        c = min(w for _, _, w in path)
        for u, v, _ in path:
            residual.add_edge(u, v, residual.weight(u, v) - c)
            residual.add_edge(v, u, residual.weight(v, u) + c)

    new_max_flow = Graph(graph.n, directed=True)
    for u, v, w in graph.edges:
        cap = w + 1 if (u, v) == e else w
        new_max_flow.add_edge(u, v, max(0, cap - residual.weight(u, v)))

    return new_max_flow