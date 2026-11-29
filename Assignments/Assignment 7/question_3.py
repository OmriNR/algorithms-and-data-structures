from DataStructures.graph import Graph
from Algorithems.GraphsAlgorithms.topological_sort import topological_sort_dfs
def does_graph_has_multiple_topological_sorts(graph : Graph):

    topological_sort = topological_sort_dfs(graph)

    n = len(topological_sort)
    for i in range(n - 1):
        u = topological_sort[i]
        v = topological_sort[i + 1]

        if not graph.are_neighbors(u, v):
            return True

    return False

def get_two_topological_sorts(graph : Graph):
    t1 = topological_sort_dfs(graph)
    n = len(graph)
    for i in range(n - 1):
        u = t1[i]
        v = t1[i + 1]

        if not graph.are_neighbors(u,v):
            t2 = t1.copy()
            t2[i], t2[i + 1] = t2[i + 1], t2[i]
            return t1, t2

    return None
