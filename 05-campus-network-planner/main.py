import argparse
import csv
import os
import random
import sys
import time

import matplotlib

from network import BUILDINGS, CABLES, bellman_ford, dijkstra, kruskal, path_to, prim, total

NODES = list(BUILDINGS)
POS = {"A": (0, 1), "B": (1, 2), "C": (1, 0), "D": (3, 2), "E": (3, 0), "F": (4, 1)}
FULL_SIZES = [500, 1000, 2000, 5000, 10000, 20000, 50000]
QUICK_SIZES = [100, 300, 1000, 2000]


def parse_args():
    p = argparse.ArgumentParser(description="Campus network planner: Kruskal, Prim, Dijkstra")
    p.add_argument("--quick", action="store_true", help="small random graphs, runs in a few seconds")
    p.add_argument("--no-show", action="store_true", help="save the plots without opening windows")
    p.add_argument("--max-n", type=int, default=None, help="drop benchmark sizes above this value")
    p.add_argument("--seed", type=int, default=11)
    p.add_argument("--out", default="results")
    return p.parse_args()


def random_graph(n, rng):
    nodes = list(range(n))
    edges = {}
    for i in range(1, n):
        j = rng.randrange(i)
        edges[(j, i)] = rng.randint(1, 100)
    for _ in range(3 * n):
        a, b = rng.sample(nodes, 2)
        key = (min(a, b), max(a, b))
        edges.setdefault(key, rng.randint(1, 100))
    return nodes, [(a, b, w) for (a, b), w in edges.items()]


def verify_campus():
    mst, _ = kruskal(NODES, CABLES)
    ok = total(mst) == 15 and len(mst) == len(NODES) - 1
    ok = ok and all(total(prim(NODES, CABLES, s)) == 15 for s in NODES)
    dist, _ = dijkstra(NODES, CABLES, "A")
    return ok and dist == bellman_ford(NODES, CABLES, "A") and total(CABLES) == 40


def draw(path, highlight, title):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.5))
    hl = {frozenset((u, v)) for u, v, _ in highlight}
    for u, v, w in CABLES:
        (x1, y1), (x2, y2) = POS[u], POS[v]
        on = frozenset((u, v)) in hl
        ax.plot([x1, x2], [y1, y2], color="green" if on else "lightgray", lw=3 if on else 1.5, zorder=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
    for n, (x, y) in POS.items():
        ax.scatter([x], [y], s=900, color="#1f77b4", zorder=2)
        ax.text(x, y, n, color="white", ha="center", va="center", fontweight="bold", zorder=3)
        ax.text(x, y - 0.3, BUILDINGS[n], ha="center", va="top", fontsize=8)
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    return fig


def campus_demo(out):
    mst, examined = kruskal(NODES, CABLES)
    print("Kruskal:", [f"{u}-{v}({w})" for u, v, w in mst], "total", total(mst), "examined", examined)
    pm = prim(NODES, CABLES, "A")
    print("Prim from A:", [f"{u}-{v}({w})" for u, v, w in pm], "total", total(pm))
    print(f"All cables cost {total(CABLES)}; MST saves {100 * (1 - total(mst) / total(CABLES)):.1f}%")
    dist, parent = dijkstra(NODES, CABLES, "A")
    for n in NODES:
        print(f"A -> {n}: {dist[n]} via {' > '.join(path_to(parent, n))}")
    f1 = draw(os.path.join(out, "mst.png"), mst, f"Minimum spanning tree (cost {total(mst)})")
    sp = [(parent[n], n, 0) for n in NODES if parent[n]]
    f2 = draw(os.path.join(out, "shortest_paths.png"), sp, "Shortest-path tree from A (Server Room)")
    return [f1, f2]


def timed(fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    return time.perf_counter() - start, result
  def benchmark(sizes, seed):
    rng = random.Random(seed)
    rows = []
    for n in sizes:
        nodes, edges = random_graph(n, rng)
        tk, mk = timed(kruskal, nodes, edges)
        tp, mp = timed(prim, nodes, edges, 0)
        td, (dist, _) = timed(dijkstra, nodes, edges, 0)
        if total(mk[0]) != total(mp):
            print(f"FAILED: Kruskal and Prim disagree at n={n}")
            sys.exit(1)
        if n <= 1000 and dist != bellman_ford(nodes, edges, 0):
            print(f"FAILED: Dijkstra differs from Bellman-Ford at n={n}")
            sys.exit(1)
        for name, t in (("Kruskal", tk), ("Prim", tp), ("Dijkstra", td)):
            rows.append((name, n, len(edges), t))
        print(f"n={n:6d} E={len(edges):6d} kruskal={tk:.4f}s prim={tp:.4f}s dijkstra={td:.4f}s mst={total(mk[0])}")
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["algorithm", "vertices", "edges", "seconds"])
        for name, n, e, t in rows:
            w.writerow([name, n, e, f"{t:.6f}"])


def bench_plot(rows, path):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 4))
    for name in ("Kruskal", "Prim", "Dijkstra"):
        pts = [(r[2], r[3]) for r in rows if r[0] == name]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=name)
    ax.set_title("Random connected graphs")
    ax.set_xlabel("edges")
    ax.set_ylabel("seconds")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    return fig


def main():
    args = parse_args()
    if args.no_show:
        matplotlib.use("Agg")
    if not verify_campus():
        print("correctness check failed")
        return 1
    print("correctness check passed")
    os.makedirs(args.out, exist_ok=True)
    figs = campus_demo(args.out)
    sizes = QUICK_SIZES if args.quick else FULL_SIZES
    if args.max_n:
        sizes = [n for n in sizes if n <= args.max_n]
    print()
    rows = benchmark(sizes, args.seed)
    save_csv(rows, os.path.join(args.out, "benchmark.csv"))
    figs.append(bench_plot(rows, os.path.join(args.out, "benchmark.png")))
    print(f"saved to {args.out}/")
    if not args.no_show:
        import matplotlib.pyplot as plt

        plt.show()
    return 0


if __name__ == "__main__":
    sys.exit(main())
