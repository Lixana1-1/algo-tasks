# Insertion Sort: Empirical Analysis

Lecture 1 mini project. Implements insertion sort with counters for key comparisons and element shifts, then times it on sorted, reverse-sorted and random inputs for n = 100 to 5000.

## Run

```
pip install -r requirements.txt
python -m unittest
python experiment.py --quick --no-show
python experiment.py
```

Flags: `--quick` (small sizes), `--no-show` (save the plot, no window), `--max-n N`, `--seed S`, `--out DIR`.

Before timing, the script checks insertion sort against `sorted()` and checks the comparison and shift counts of the sorted and reverse cases against the formulas.

Output goes to `results/results.csv` and `results/plot.png`.

## What the results show

| Case | Comparisons | Shifts | Growth |
|---|---|---|---|
| sorted | n - 1 | 0 | O(n) |
| reverse | n(n-1)/2 | n(n-1)/2 | O(n^2) |
| random | about n^2/4 | about n^2/4 | O(n^2) |

Tripling n multiplies the worst-case time by about 9.
