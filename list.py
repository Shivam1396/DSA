def adjacency_list_dictionary(V, edges):
    adj_list = {i: [] for i in range(V)}
    for v1, v2 in edges:
        adj_list[v1].append(v2)
    for vertex, neighbors in adj_list.items():
        print(f"{vertex} -> {' '.join(map(str, neighbors))}")
V = 3
edges = [[0, 1], [1, 2], [2, 0]]
adjacency_list_dictionary(V, edges)
