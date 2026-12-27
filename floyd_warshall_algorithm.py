# All Pair Shortest Path

import numpy as np
import time

def all_pair_shortest_path(graph):
    
    d = np.array([graph, graph])
    
    for k in range(len(graph[0])):
        for i in range(len(graph[0])):
            for j in range(len(graph[0])):
                d[1, i, j] = min(d[0, i, j], (d[0, i, k] + d[0, k, j]))
          
        d[0] = d[1]  
        
    return d[1]

inf = float("inf")

graph = np.array([
    [0, 3, 8, inf, -4],
    [inf, 0, inf, 1, 7],
    [inf, 4, 0, inf, inf],
    [2, inf, -5, 0, inf],
    [inf, inf, inf, 6, 0]
])

start_time = time.perf_counter()

print(all_pair_shortest_path(graph))

end_time = time.perf_counter()

print("\nTotal time taken: ", end_time-start_time)