import argparse
import csv
import os
import random
import sys
import time

import matplotlib

from planner import CycleError, is_valid_order, kahn_order, topological_order

FULL_SIZES = [1000, 5000, 10000, 20000, 50000, 100000]
QUICK_SIZES = [500, 1000, 5000, 10000]


def parse_args():
    p = argparse.ArgumentParser(description="Topological sort scaling benchmark")
    p.add_argument("--quick", action="store_true", help="small sizes, runs in a few seconds")
    p.add_argument("--no-show", action="store_true", help="save the plot without opening a window")
    p.add_argument("--max-n", type=int, default=None, help="drop sizes above this value")
    p.add_argument("--seed", type=int, default=5)
    p.add_argument("--out", default="results")
    return p.parse_args()


def random_dag(n, edges_per_node, rng):
    prereqs = {i: [] for i in range(n)}
    perm = list(range(n))
    rng.shuffle(perm)
    edges = 0
    for i in range(1, n):
        for _ in range(edges_per_node):
            j = rng.randrange(i)
            if perm[j] not in prereqs[perm[i]]:
                prereqs[perm[i]].append(perm[j])
                edges += 1
    return prereqs, edges


def chain(n):
    prereqs = {0: []}
    for i in range(1, n):
        prereqs[i] = [i - 1]
    return prereqs, n - 1


def verify():
    rng = random.Random(0)
    for _ in range(100):
        prereqs, _ = random_dag(rng.randint(1, 40), 2, rng)
        if not is_valid_order(prereqs, topological_order(prereqs)):
            return False
        if not is_valid_order(prereqs, kahn_order(prereqs)):
            return False
    for bad in ({"a": ["a"]}, {"a": ["c"], "b": ["a"], "c": ["b"]}):
        try:
            topological_order(bad)
            return False
        except CycleError:
            pass
        try:
            kahn_order(bad)
            return False
        except CycleError:
            pass
    return True


def timed(fn, prereqs):
    start = time.perf_counter()
    order = fn(prereqs)
    return time.perf_counter() - start, order


def run(sizes, seed):
    rng = random.Random(seed)
    rows = []
    for shape, make in (("random DAG", lambda n: random_dag(n, 3, rng)), ("long chain", chain)):
        for n in sizes:
            prereqs, edges = make(n)
            for name, fn in (("DFS", topological_order), ("Kahn (BFS)", kahn_order)):
                t, order = timed(fn, prereqs)
                if not is_valid_order(prereqs, order):
                    print(f"FAILED: {name} on {shape} n={n}")
                    sys.exit(1)
                rows.append((shape, name, n, n + edges, t))
                print(f"{shape:11s} {name:11s} V={n:7d} V+E={n + edges:7d} {t:.4f}s")
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["graph", "algorithm", "vertices", "v_plus_e", "seconds"])
        for shape, name, n, ve, t in rows:
            w.writerow([shape, name, n, ve, f"{t:.6f}"])


def save_plot(rows, path, show):
    import matplotlib.pyplot as plt
  shapes = sorted({r[0] for r in rows})
    fig, axes = plt.subplots(1, len(shapes), figsize=(11, 4))
    for ax, shape in zip(axes, shapes):
        for name in ("DFS", "Kahn (BFS)"):
            pts = [(r[3], r[4]) for r in rows if r[0] == shape and r[1] == name]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=name)
        ax.set_title(shape)
        ax.set_xlabel("V + E")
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
    sizes = QUICK_SIZES if args.quick else FULL_SIZES
    if args.max_n:
        sizes = [n for n in sizes if n <= args.max_n]
    if not verify():
        print("correctness check failed")
        return 1
    print("correctness check passed")
    os.makedirs(args.out, exist_ok=True)
    rows = run(sizes, args.seed)
    save_csv(rows, os.path.join(args.out, "benchmark.csv"))
    save_plot(rows, os.path.join(args.out, "benchmark.png"), not args.no_show)
    print(f"saved to {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
