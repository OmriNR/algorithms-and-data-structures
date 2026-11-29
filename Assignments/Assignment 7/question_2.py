from DataStructures.graph import Graph
from Algorithems.GraphsAlgorithms.graph_search import dfs_graph_search
from Algorithems.GraphsAlgorithms.topological_sort import topological_sort_dfs

def is_path_not_simple(graph: Graph, s: int, t: int) -> bool:
    n = len(graph)

    reachable_from_s = [False] * n
    for v in dfs_graph_search(graph, s):
        reachable_from_s[v] = True

    if not reachable_from_s[t]:
        return False

    inverted_graph = Graph(n, directed=True)
    for u, v, w in graph.edges:
        inverted_graph.add_edge(v, u, w)

    reaches_t = [False] * n
    for v in dfs_graph_search(inverted_graph, t):
        reaches_t[v] = True

    sub_graph = Graph(n, directed=True)
    for u, v, w in graph.edges:
        if reachable_from_s[u] and reaches_t[u] and reachable_from_s[v] and reaches_t[v]:
            sub_graph.add_edge(u, v, w)

    try:
        topological_sort_dfs(sub_graph)
    except ValueError:
        return True

    return False
