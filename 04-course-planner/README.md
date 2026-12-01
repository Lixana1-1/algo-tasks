# Course Planner

Graph lecture (BFS, DFS, topological sort) project. Orders courses so every prerequisite comes first, and reports a prerequisite cycle when no valid plan exists. A benchmark checks that the running time grows linearly with V + E.

## How it works

- Courses are vertices, a prerequisite is a directed edge `prereq -> course`.
- DFS with three colors (white, gray, black), written with an explicit stack so long chains do not hit the recursion limit. A finished course goes to the front of the order.
- Reaching a gray vertex means a back edge, so the cycle is printed.
- `kahn_order` does the same job with BFS and in-degrees.
- `plan_semesters` groups courses by longest prerequisite chain, with an optional limit per semester.

Complexity: O(V + E).

## Run

```
pip install -r requirements.txt
python -m unittest
python planner.py courses.json
python planner.py courses.json --limit 2
python planner.py courses_cycle.json
python benchmark.py --quick --no-show
python benchmark.py
```

Input format: JSON object, course name to list of prerequisites.

Benchmark flags: `--quick` (small sizes), `--no-show` (save the plot, no window), `--max-n N`, `--seed S`, `--out DIR`. Output: `results/benchmark.csv` and `results/benchmark.png`.

Before timing, both algorithms are checked on random graphs and on cycles, and every timed order is checked to respect all prerequisites.
