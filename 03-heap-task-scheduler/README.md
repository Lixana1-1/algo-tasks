# Heap Task Scheduler

Lecture 3 (Heap Sort) project. A scheduler that always runs the most urgent task next, built on a max-heap written from scratch.

## Files

- `heap.py`: `MaxHeap` (insert, extract_max, build from list) and in-place `heap_sort`.
- `scheduler.py`: `HeapScheduler` (O(log n) per operation) and `SortedListScheduler` (re-sorts after every insert) for comparison.
- `benchmark.py`: checks correctness, then times both schedulers and `heap_sort` against `sorted()`.
- `test_heap.py`: unit tests.

## Run

```
pip install -r requirements.txt
python -m unittest
python benchmark.py --quick --no-show
python benchmark.py
```

Flags: `--quick` (small sizes), `--no-show` (save the plot, no window), `--max-n N`, `--seed S`, `--out DIR`.

Output: `results/benchmark.csv` and `results/benchmark.png`.

Before timing, the script checks the lecture example (A3, B9, C5, D7 runs as B, D, C, A), checks `heap_sort` and `MaxHeap` against `sorted()`, and checks that both schedulers give the same run order.

Tasks with equal priority run first come, first served.
