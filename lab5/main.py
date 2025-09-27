# Задача о наидлиннейшем пути из вершины s в вершину t в направленном графе 
from collections import defaultdict


def longest_path(n, edges, s, t):

    graph = defaultdict(list)  
    incoming_edges = defaultdict(list)  
    lengths = {} 

    for u, v, length in edges:
        graph[u].append(v)
        incoming_edges[v].append(u)
        lengths[(u, v)] = length

    
    OPT = [-float('inf')] * (n + 1) # массив для хранения максимальной длины пути
    x = [-1] * (n + 1) # массив для хранения предпоследней вершины в пути

    OPT[s] = 0

    order = topological_sort(n, graph)

    for u in order:
        if u == t:
            break
        for v in graph[u]:
            if OPT[u] + lengths[(u, v)] > OPT[v]:
                OPT[v] = OPT[u] + lengths[(u, v)]
                x[v] = u

    if OPT[t] == -float('inf'):
        print("Вершина t недостижима из вершины s")
        return

    path = []
    current = t
    while current != -1:
        path.append(current)
        current = x[current]
    path.reverse()  

    print(f"Наидлиннейший путь из вершины {s} в вершину {t}: {path}")
    print(f"Максимальная длина пути: {OPT[t]}")

def topological_sort(n, graph):
    visited = [False] * (n + 1)
    order = []

    def dfs(v):
        visited[v] = True
        for neighbor in graph[v]:
            if not visited[neighbor]:
                dfs(neighbor)
        order.append(v)

    for i in range(1, n + 1):
        if not visited[i]:
            dfs(i)

    order.reverse()
    return order

n = 6  
edges = [
    (1, 2, 5),  
    (1, 3, 3),  
    (3, 4, 4),  
    (4, 5, 2),  
    (5, 6, 1)  
]
s = 1  
t = 6  


longest_path(n, edges, s, t)
