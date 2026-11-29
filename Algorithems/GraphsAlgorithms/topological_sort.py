from DataStructures.graph import Graph
from DataStructures.queue import Queue

def khan(graph: Graph) -> list[int]:
    if not graph.directed:
        raise ValueError("Topological sort is only defined for directed")

    in_deg = [0] * graph.n
    for u in range(graph.n):
        for v in graph.neighbors(u):
            in_deg[v] += 1

    queue = Queue
    for u in range(graph.n):
        if in_deg[u] == 0:
            queue.enqueue(u)

    order = []

    while not queue.is_empty():
        u = queue.dequeue()
        order.append(u)

        for v in graph.neighbors(u):
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.enqueue(v)

    if len(order) != graph.n:
        raise ValueError("Graph contains a cycle topological sort does not exist.")

    return order

def topological_sort_dfs(graph: Graph) -> list[int]:
    if not graph.directed:
        raise ValueError("Topological sort is only defined for directed graphs.")

    state = [0] * graph.n
    stack = []

    def dfs(u: int) -> None:
        state[u] = 1

        for v in graph.neighbors(u):
            if state[v] == 1:
                raise ValueError("Graph contains a cycle; topological sort does not exist.")
            if state[v] == 0:
                dfs(v)

        state[u] = 2
        stack.append(u)

    for u in range(graph.n):
        if state[u] == 0:
            dfs(u)

    stack.reverse()
    return stack