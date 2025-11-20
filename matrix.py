class Graph:
    def __init__(self, n):
        self.n = n
        self.matrix = [[0] * n for _ in range(n)]

    def add_edge(self, src, dest):
        self.matrix[src][dest] = 1
        self.matrix[dest][src] = 1 

    def remove_edge(self, src, dest):
        self.matrix[src][dest] = 0
        self.matrix[dest][src] = 0

    def print_matrix(self):
        for row in self.matrix:
            print(row)

graph = Graph(4)
graph.add_edge(0, 1)
graph.add_edge(0, 2)
graph.add_edge(1, 3)
graph.print_matrix()
