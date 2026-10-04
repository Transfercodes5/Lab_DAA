import numpy as np
from typing import Tuple

maze = np.array([
    [0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,0],
    [0,1,0,1,0,0,0,0,0],
    [0,1,1,1,0,1,1,1,0],
    [0,1,0,0,0,0,0,1,0],
    [0,1,1,1,1,1,1,1,0],
    [0,1,0,0,0,0,0,1,0],
    [0,1,0,1,1,1,1,1,0],
    [0,0,0,0,0,0,0,0,0],
])

import time
from IPython.display import clear_output

def show(maze, visited):
    maze2 = maze.copy()

    for node in visited:
        maze2[node] = 7
        
        clear_output(wait=True)   
        print(maze2)
        
        time.sleep(1)
        
def adjacent(maze, pos:Tuple[int, int]):
    
    i = pos[0]
    j = pos[1]
    
    nodes = []
    
    if maze[i, j+1]:
        nodes.append((i, j+1))
        
    if maze[i, j-1]:
        nodes.append((i, j-1))
        
    if maze[i+1, j]:
        nodes.append((i+1, j))
    
    if maze[i-1, j]:
        nodes.append((i-1, j))        
               
    return nodes 

def bfs(maze, start:Tuple[int, int]):
    
    queue = [start]
    visited = []
    
    while len(queue) != 0:
        
        nodes = adjacent(maze, queue[0])
        
        for node in nodes:
            if node not in visited:
                queue.append(node)
        
        visited.append(queue.pop(0))
        
    return visited

def dfs(maze, start:Tuple[int, int]):
    
    stack = [start]
    visited = []
    
    while len(stack) != 0:
        
        if stack[-1] not in visited:
            visited.append(stack[-1])
        
        nodes = [node for node in adjacent(maze, stack[-1]) if node not in visited]
    
        if len(nodes) != 0:
            stack.append(nodes[0])

        else:
            stack.pop()

    return visited

def dijkstra(maze, start:Tuple[int, int]):
    
    maze = maze.copy()

    visited = bfs(maze, start)

    for i, node in enumerate(visited):
        maze[node] = i+1

    for node in visited:
        if node != start:
            maze[node] = min([maze[idx] + 1 for idx in adjacent(maze, node)])
        
    for node in visited:
        if node != start:
            maze[node] = maze[node] - 1
    
    return maze

def shortest_path(maze, start:Tuple[int, int], end:Tuple[int, int]):
    
    maze = maze.copy()
    maze = maze.astype("object")
    path_cost = dijkstra(maze, start)
    
    pos = end

    while pos != start:
        
        i, j = zip(*adjacent(maze, pos))
        
        maze[pos] = "*"
        
        pos = (i[np.argmin(path_cost[i, j])], j[np.argmin(path_cost[i, j])])
    
    maze[start] = "S"
    maze[end] = "E"
    
    return maze
        
def print_shortest_path(maze, start:Tuple[int, int], end:Tuple[int, int]):
    
    for i in shortest_path(maze, start, end):
        for j in i:
            print(j, end="")

        print()
        
print_shortest_path(maze, (1,7), (7, 3))


