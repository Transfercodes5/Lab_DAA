# Maze Pathfinding Project (DAA Lab)

This project compares three algorithms for solving mazes:
- **BFS (Breadth-First Search)**
- **DFS (Depth-First Search)**
- **Dijkstra's Algorithm**

The objective is to compare how each algorithm performs in terms of:
- Path length (optimality)
- Number of states explored
- Execution time
- Peak memory (queue/stack/heap size)

---

## Files in v2:

- `maze_utils.py`: Functions to load mazes from `.txt` files, save mazes, find neighbors, and generate mazes with loops.
- `algorithms.py`: BFS, DFS, and Dijkstra implementations tracking metrics.
- `gui.py`: Tkinter GUI to visualize the algorithms solving the maze step by step.
- `benchmark.py`: Runs all 3 algorithms on the test mazes and prints comparison tables.
- `mazes/`: Folder containing test mazes (`maze_small_9x9.txt`, `maze_medium_25x25.txt`, `maze_large_51x51.txt`, and custom mazes).

---

## How to Run:

1. **Run GUI Visualizer:**
```bash
python3 gui.py
```

2. **Run Benchmark Script:**
```bash
python3 benchmark.py
```

---

## Key Observations:

1. **Path Quality:**
   - BFS and Dijkstra always find the shortest path (optimal).
   - DFS finds a valid path, but it is often much longer (suboptimal) because it explores deeply along whatever branch it picks first.

2. **States Explored:**
   - In unweighted mazes, BFS and Dijkstra explore the exact same number of states because all edge weights are 1.

3. **Time Taken:**
   - BFS is faster than Dijkstra because deque push and pop are O(1), while Dijkstra's priority queue takes O(log V) time for heap operations.

4. **Memory:**
   - BFS and Dijkstra memory is proportional to the width of the frontier.
   - DFS memory is proportional to the depth of the search path.
