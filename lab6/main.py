from collections import deque, defaultdict


def build_directed_graph(V1, V2, edges):
    G_star = defaultdict(list)
    s = 's'
    t = 't'

    for u, v in edges:
        if u in V1 and v in V2:
            G_star[u].append(v)

    for u in V1:
        G_star[s].append(u)

    for v in V2:
        G_star[v].append(t)

    return G_star


def bfs_path(graph, start, end):
    queue = deque([start])
    paths = {start: []}

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in paths:
                paths[neighbor] = paths[node] + [(node, neighbor)]
                queue.append(neighbor)
                if neighbor == end:
                    return paths[neighbor]
    return None


def adjust_graph(graph, path):
    graph[path[0][0]].remove(path[0][1])
    graph[path[-1][0]].remove(path[-1][1])

    for u, v in path[1:-1]:
        graph[u].remove(v) 
        graph[v].append(u)


def max_matching(V1, V2, edges):
    G_star = build_directed_graph(V1, V2, edges)

    while True:
        path = bfs_path(G_star, 's', 't')
        if not path:
            break
        adjust_graph(G_star, path)

    matching = set()
    for v in V2:
        for u in G_star[v]:
            if u in V1:
                matching.add((u, v))

    return matching


V1 = {'a', 'b', 'c'}
V2 = {'x', 'y', 'z'}
edges = [('a', 'x'), ('b', 'x'), ('b', 'y'), ('c', 'y'),('c', 'x'),('c', 'z')]

matching = max_matching(V1, V2, edges)

print("Наибольшее паросочетание:", matching)