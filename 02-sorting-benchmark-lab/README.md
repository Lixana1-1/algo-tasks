# Sorting Benchmark Lab

Lecture 2 (Divide and Conquer) mini project. Compares insertion sort, merge sort, quicksort (random pivot and last pivot) and Python `sorted()` on random, sorted and reversed data.

## Run

```
pip install -r requirements.txt
python -m unittest
python benchmark.py --quick --no-show
python benchmark.py
```

Flags: `--quick` (small sizes), `--no-show` (save the plot, no window), `--max-n N`, `--repeats R`, `--seed S`, `--out DIR`.

Output: `results/benchmark.csv` and `results/benchmark.png` (log scale).

Before timing, every algorithm is checked against `sorted()` on random arrays, and every timed run is checked against the expected result.

## Notes

- Merge sort is Theta(n log n) on every input.
- Quicksort with the last element as pivot (as in the lecture) hits its O(n^2) worst case on sorted and reversed input, so it only runs up to n = 3000 there.
- Quicksort with a random pivot avoids that worst case and runs on every size.
- Insertion sort only runs up to n = 5000.
- `sorted()` (Timsort) is a merge-sort hybrid and is fastest, especially on sorted data.
