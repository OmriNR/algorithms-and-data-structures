from DataStructures.graph import Graph
from DataStructures.queue import Queue
from DataStructures.stack import Stack

WHITE, GRAY, BLACK = 0, 1, 2   # not discovered / discovered / finished

def bfs_graph_search(graph: Graph, s: int):
	n = len(graph)
	visited = [False] * n
	order = []
	
	queue = Queue()
	visited[s] = True
	queue.enqueue(s)
	
	while not queue.is_empty():
		u = queue.dequeue()
		order.append(u)
		for v in graph.neighbors(u):
			if not visited[v]:
				visited[v] = True
				queue.enqueue(v)
	return order
	
def dfs_graph_search(g : Graph, s: int):
	n = len(g)
	visited = [False] * n
	order = []
	
	st = Stack()
	st.push(s)
	while not st.is_empty():
		u = st.pop()
		if visited[u]:
			continue
		visited[u] = True
		order.append(u)
		for v in g.neighbors(u):
			if not visited[v]:
				st.push(v)
	return order

def all_paths_dfs(graph: Graph, s: int, t: int) -> list[list[tuple[int, int]]]:
	paths = []
	on_path = [False] * len(graph)
	edges = []

	def visit(u : int):
		on_path[u] = True
		if u == t:
			paths.append(list(edges))
		else:
			for v in graph.neighbors(u):
				if not on_path[v]:
					edges.append((u,v,graph))
					visit(v)
					edges.pop()
		on_path[u] = False

	visit(s)
	return paths

def find_augmenting_path(graph: Graph, s: int, t: int):
	n = len(graph)
	visited = [False] * n
	parent = [None] * n

	st = Stack()
	visited[s] = True
	st.push(s)
	while not st.is_empty():
		u = st.pop()
		if u == t:
			break

		for v in graph.neighbors(u):
			if not visited[v] and graph.weight(u,v) > 0:
				visited[v] = True
				parent[v] = u
				st.push(v)

	if not visited[t]:
		return None

	path = []
	v = t
	while v != s:
		u = parent[v]
		path.append((u, v, graph.weight(u, v)))
		v = u
	path.reverse()
	return path