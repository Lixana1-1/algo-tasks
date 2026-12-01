import argparse
import csv
import os
import random
import sys
import time

import matplotlib

from insertion_sort import insertion_sort

CASES = {
    "sorted": lambda n: list(range(n)),
    "reverse": lambda n: list(range(n, 0, -1)),
    "random": lambda n: random.sample(range(n * 10), n),
}
FULL_SIZES = [100, 250, 500, 1000, 2000, 3000, 4000, 5000]
QUICK_SIZES = [100, 250, 500, 1000]


def parse_args():
    p = argparse.ArgumentParser(description="Insertion sort empirical analysis")
    p.add_argument("--quick", action="store_true", help="small sizes, runs in a few seconds")
    p.add_argument("--no-show", action="store_true", help="save the plot without opening a window")
    p.add_argument("--max-n", type=int, default=None, help="drop sizes above this value")
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--out", default="results")
    return p.parse_args()


def verify():
    rng = random.Random(0)
    for _ in range(200):
        a = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        if insertion_sort(a)[0] != sorted(a):
            return False
    return True


def check_counts(case, n, comparisons, shifts):
    if case == "sorted":
        return comparisons == n - 1 and shifts == 0
    if case == "reverse":
        return comparisons == shifts == n * (n - 1) // 2
    return True


def run(sizes):
    data = {name: [] for name in CASES}
    for name, make in CASES.items():
        for n in sizes:
            arr = make(n)
            start = time.perf_counter()
            result, comparisons, shifts = insertion_sort(arr)
            elapsed = time.perf_counter() - start
            if result != sorted(arr) or not check_counts(name, n, comparisons, shifts):
                print(f"FAILED: {name} n={n}")
                sys.exit(1)
            data[name].append((n, comparisons, shifts, elapsed))
            print(f"{name:8s} n={n:5d} comparisons={comparisons:9d} shifts={shifts:9d} {elapsed:.4f}s")
    return data


def save_csv(data, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "n", "comparisons", "shifts", "seconds"])
        for name, rows in data.items():
            for n, c, s, t in rows:
                w.writerow([name, n, c, s, f"{t:.6f}"])


def save_plot(data, path, show):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for name, rows in data.items():
        ns = [r[0] for r in rows]
        axes[0].plot(ns, [r[3] for r in rows], marker="o", label=name)
        axes[1].plot(ns, [r[2] for r in rows], marker="o", label=name)
    axes[0].set_title("Running time")
    axes[0].set_ylabel("seconds")
    axes[1].set_title("Element shifts")
    axes[1].set_ylabel("shifts")
    for ax in axes:
        ax.set_xlabel("n")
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
    random.seed(args.seed)
    sizes = QUICK_SIZES if args.quick else FULL_SIZES
    if args.max_n:
        sizes = [n for n in sizes if n <= args.max_n]
    if not verify():
        print("insertion_sort is wrong")
        return 1
    print("correctness check passed")
    os.makedirs(args.out, exist_ok=True)
    data = run(sizes)
    save_csv(data, os.path.join(args.out, "results.csv"))
    save_plot(data, os.path.join(args.out, "plot.png"), not args.no_show)
    print(f"saved to {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
  
