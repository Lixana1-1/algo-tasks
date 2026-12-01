import argparse
import csv
import os
import random
import sys
import time

import matplotlib

from sorts import ALGORITHMS, SLOW

INPUTS = {
    "random": lambda n: random.sample(range(n * 10), n),
    "sorted": lambda n: list(range(n)),
    "reversed": lambda n: list(range(n, 0, -1)),
}
FULL_SIZES = [1000, 2000, 5000, 10000, 20000, 50000]
QUICK_SIZES = [500, 1000, 2000, 5000]


def parse_args():
    p = argparse.ArgumentParser(description="Divide and conquer sorting benchmark")
    p.add_argument("--quick", action="store_true", help="small sizes, runs in a few seconds")
    p.add_argument("--no-show", action="store_true", help="save the plot without opening a window")
    p.add_argument("--max-n", type=int, default=None, help="drop sizes above this value")
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--out", default="results")
    return p.parse_args()


def verify():
    rng = random.Random(0)
    for name, fn in ALGORITHMS.items():
        for _ in range(100):
            a = [rng.randint(-20, 20) for _ in range(rng.randint(0, 60))]
            if fn(a) != sorted(a):
                print(f"{name} is wrong on {a}")
                return False
    return True


def measure(fn, data, repeats):
    best = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        result = fn(data)
        best = min(best, time.perf_counter() - start)
    return best, result


def run(sizes, repeats):
    rows = []
    for kind, make in INPUTS.items():
        for n in sizes:
            data = make(n)
            expected = sorted(data)
            for name, fn in ALGORITHMS.items():
                if n > SLOW.get(name, float("inf")) and (name != "quick (last pivot)" or kind != "random"):
                    continue
                t, result = measure(fn, data, repeats)
                if result != expected:
                    print(f"FAILED: {name} on {kind} n={n}")
                    sys.exit(1)
                rows.append((kind, name, n, t))
                print(f"{kind:9s} {name:22s} n={n:6d} {t:.4f}s")
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["input", "algorithm", "n", "seconds"])
        for kind, name, n, t in rows:
            w.writerow([kind, name, n, f"{t:.6f}"])


def save_plot(rows, path, show):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, kind in zip(axes, INPUTS):
        for name in ALGORITHMS:
            pts = [(n, t) for k, a, n, t in rows if k == kind and a == name]
            if pts:
                ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=name)
        ax.set_title(f"{kind} input")
        ax.set_xlabel("n")
        ax.set_ylabel("seconds")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.legend(fontsize=7)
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
        return 1
    print("correctness check passed")
    os.makedirs(args.out, exist_ok=True)
    rows = run(sizes, 1 if args.quick else args.repeats)
    save_csv(rows, os.path.join(args.out, "benchmark.csv"))
    save_plot(rows, os.path.join(args.out, "benchmark.png"), not args.no_show)
    print(f"saved to {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
