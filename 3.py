"""
The "Dynamic Network Vulnerability" (Tarjan's/Graphs) 
○ Problem: Given a communication network represented as an undirected graph, 
identify all "Critical Links" (Bridges). A link is critical if its removal disconnects the 
network. 
○ Complexity Requirement: Solve in O(V + E) using a single DFS pass.
"""
from collections import defaultdict

class CriticalLinks:
    def __init__(self, n):
        self.graph = defaultdict(list)
        self.n = n
        self.time = 0

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def find_bridges(self):
        visited = [False] * self.n
        disc = [0] * self.n
        low = [0] * self.n
        bridges = []

        def dfs(u, parent):
            visited[u] = True
            disc[u] = low[u] = self.time
            self.time += 1

            for v in self.graph[u]:
                if not visited[v]:
                    dfs(v, u)
                    low[u] = min(low[u], low[v])

                    if low[v] > disc[u]:
                        bridges.append((u, v))
                elif v != parent:
                    low[u] = min(low[u], disc[v])

        for i in range(self.n):
            if not visited[i]:
                dfs(i, -1)

        return bridges


# Example
g = CriticalLinks(5)
edges = [(0,1),(1,2),(2,0),(1,3),(3,4)]
for u,v in edges:
    g.add_edge(u,v)

print(g.find_bridges())