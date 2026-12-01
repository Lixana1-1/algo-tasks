import argparse
import csv
import os
import random
import sys
import time

import matplotlib

from heap import MaxHeap, heap_sort
from scheduler import HeapScheduler, SortedListScheduler

SCHED_FULL = [500, 1000, 2000, 4000, 8000]
SCHED_QUICK = [250, 500, 1000, 2000]
SORT_FULL = [1000, 5000, 10000, 20000, 50000]
SORT_QUICK = [500, 1000, 5000, 10000]


def parse_args():
    p = argparse.ArgumentParser(description="Heap scheduler and heap sort benchmark")
    p.add_argument("--quick", action="store_true", help="small sizes, runs in a few seconds")
    p.add_argument("--no-show", action="store_true", help="save the plot without opening a window")
    p.add_argument("--max-n", type=int, default=None, help="drop sizes above this value")
    p.add_argument("--seed", type=int, default=3)
    p.add_argument("--out", default="results")
    return p.parse_args()


def run_order(scheduler, tasks):
    for name, priority in tasks:
        scheduler.add(name, priority)
    order = []
    while len(scheduler):
        order.append(scheduler.run_next().name)
    return order


def verify():
    example = [("A", 3), ("B", 9), ("C", 5), ("D", 7)]
    if run_order(HeapScheduler(), example) != ["B", "D", "C", "A"]:
        return False
    rng = random.Random(0)
    for _ in range(100):
        a = [rng.randint(-30, 30) for _ in range(rng.randint(0, 50))]
        if heap_sort(a) != sorted(a):
            return False
        h = MaxHeap(a)
        if [h.extract_max() for _ in range(len(a))] != sorted(a, reverse=True):
            return False
        tasks = [(f"t{i}", rng.randint(1, 10)) for i in range(rng.randint(0, 40))]
        if run_order(HeapScheduler(), tasks) != run_order(SortedListScheduler(), tasks):
            return False
    return True


def time_scheduler(cls, n, seed):
    rng = random.Random(seed)
    tasks = [(f"t{i}", rng.randint(1, 1000)) for i in range(n)]
    s = cls()
    start = time.perf_counter()
    order = run_order(s, tasks)
    return time.perf_counter() - start, order


def time_sort(fn, data):
    start = time.perf_counter()
    result = fn(data)
    return time.perf_counter() - start, result


def run(sched_sizes, sort_sizes, seed):
    rows = []
    for n in sched_sizes:
        t_heap, o1 = time_scheduler(HeapScheduler, n, seed)
        t_list, o2 = time_scheduler(SortedListScheduler, n, seed)
        if o1 != o2:
            print(f"FAILED: schedulers disagree at n={n}")
            sys.exit(1)
        rows.append(("scheduler", "heap", n, t_heap))
        rows.append(("scheduler", "re-sort list", n, t_list))
        print(f"scheduler n={n:6d} heap={t_heap:.4f}s re-sort list={t_list:.4f}s")
    rng = random.Random(seed)
    for n in sort_sizes:
        data = [rng.randint(0, n * 10) for _ in range(n)]
        t_heap, r = time_sort(heap_sort, data)
        if r != sorted(data):
            print(f"FAILED: heap_sort wrong at n={n}")
            sys.exit(1)
        t_py, _ = time_sort(sorted, data)
        rows.append(("sort", "heap_sort", n, t_heap))
        rows.append(("sort", "sorted()", n, t_py))
        print(f"sort      n={n:6d} heap_sort={t_heap:.4f}s sorted()={t_py:.4f}s")
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["experiment", "method", "n", "seconds"])
        for exp, method, n, t in rows:
            w.writerow([exp, method, n, f"{t:.6f}"])


def save_plot(rows, path, show):
    import matplotlib.pyplot as plt
  fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, exp, title in zip(axes, ("scheduler", "sort"), ("Scheduler: add n tasks, run all", "Sorting random data")):
        for method in sorted({r[1] for r in rows if r[0] == exp}):
            pts = [(r[2], r[3]) for r in rows if r[0] == exp and r[1] == method]
            if pts:
                ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=method)
        ax.set_title(title)
        ax.set_xlabel("n")
        ax.set_ylabel("seconds")
        ax.legend()
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    if show:
        plt.show()
    plt.close(fig)


def main():
    args = parse_args()
    if args.no_show:
        matplotlib.use("Agg")
    sched = SCHED_QUICK if args.quick else SCHED_FULL
    sorts = SORT_QUICK if args.quick else SORT_FULL
    if args.max_n:
        sched = [n for n in sched if n <= args.max_n]
        sorts = [n for n in sorts if n <= args.max_n]
    if not verify():
        print("correctness check failed")
        return 1
    print("correctness check passed")
    os.makedirs(args.out, exist_ok=True)
    rows = run(sched, sorts, args.seed)
    save_csv(rows, os.path.join(args.out, "benchmark.csv"))
    save_plot(rows, os.path.join(args.out, "benchmark.png"), not args.no_show)
    print(f"saved to {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
