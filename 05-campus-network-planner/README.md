# Campus Network Planner

Lecture 4 (Greedy Algorithms) project. Plans cable layout between six campus buildings with Kruskal and Prim (minimum spanning tree), and finds shortest routes from the server room with Dijkstra.

## Files

- `network.py`: union-find, Kruskal, Prim (heap), Dijkstra (heap), path rebuild, Bellman-Ford (used only to check Dijkstra).
- `main.py`: checks correctness, prints the campus results, draws `results/mst.png` and `results/shortest_paths.png`, then times Kruskal, Prim and Dijkstra on random graphs (`results/benchmark.csv`, `results/benchmark.png`).
- `test_network.py`: unit tests.

## Run

```
pip install -r requirements.txt
python -m unittest
python main.py --quick --no-show
python main.py
```

Flags: `--quick` (small random graphs), `--no-show` (save plots, no windows), `--max-n N`, `--seed S`, `--out DIR`.

Before anything else, the script checks Kruskal, Prim from every start and Dijkstra against the known campus answers. On random graphs it checks that Kruskal and Prim give the same total, and Dijkstra against Bellman-Ford up to 1000 vertices.

## Result

Buildings: A Server Room, B Lab 1, C Lab 2, D Hall 1, E Hall 2, F Library. All 9 cables cost 40. The MST uses 5 cables for a total of 15 (62.5% saved). Shortest route A to F costs 13.

Note: the lecture slide gives the nine cable costs in a drawing. The edge-to-weight mapping used here (A-B 4, A-C 3, B-C 2, B-D 7, C-D 5, C-E 8, D-E 2, D-F 6, E-F 3) reproduces every number on the slides (Kruskal steps, total 15, 40, distance 13). Check it against the slide figure.
