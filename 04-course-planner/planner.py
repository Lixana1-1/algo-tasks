import argparse
import json
import sys
from collections import defaultdict, deque

WHITE, GRAY, BLACK = 0, 1, 2


class CycleError(Exception):
    def __init__(self, cycle):
        self.cycle = cycle
        super().__init__(" -> ".join(str(c) for c in cycle))


def build_graph(prereqs):
    graph = defaultdict(list)
    for course, needs in prereqs.items():
        graph[course]
        for p in needs:
            graph[p].append(course)
    return graph


def topological_order(prereqs):
    graph = build_graph(prereqs)
    color = {c: WHITE for c in graph}
    order = []
    for root in sorted(graph, key=str):
        if color[root] != WHITE:
            continue
        color[root] = GRAY
        path = [root]
        stack = [iter(sorted(graph[root], key=str))]
        while stack:
            advanced = False
            for v in stack[-1]:
                if color[v] == GRAY:
                    start = path.index(v)
                    raise CycleError(path[start:] + [v])
                if color[v] == WHITE:
                    color[v] = GRAY
                    path.append(v)
                    stack.append(iter(sorted(graph[v], key=str)))
                    advanced = True
                    break
            if not advanced:
                stack.pop()
                u = path.pop()
                color[u] = BLACK
                order.append(u)
    order.reverse()
    return order


def kahn_order(prereqs):
    graph = build_graph(prereqs)
    indegree = {c: 0 for c in graph}
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1
    queue = deque(c for c in sorted(graph, key=str) if indegree[c] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in sorted(graph[u], key=str):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(graph):
        raise CycleError(["cycle"])
    return order


def is_valid_order(prereqs, order):
    pos = {c: i for i, c in enumerate(order)}
    if len(pos) != len(order):
        return False
    for course, needs in prereqs.items():
        if course not in pos:
            return False
        for p in needs:
            if p not in pos or pos[p] >= pos[course]:
                return False
    return True


def plan_semesters(prereqs, max_per_semester=None):
    order = topological_order(prereqs)
    level = {}
    for c in order:
        level[c] = 1 + max((level[p] for p in prereqs.get(c, [])), default=0)
    by_level = defaultdict(list)
    for c in order:
        by_level[level[c]].append(c)
    semesters = []
    done = set()
    for lv in sorted(by_level):
        pending = list(by_level[lv])
        while pending:
            ready = [c for c in pending if all(p in done for p in prereqs.get(c, []))]
            take = ready if max_per_semester is None else ready[:max_per_semester]
            semesters.append(take)
            done.update(take)
            pending = [c for c in pending if c not in take]
    return semesters


def parse_args(argv):
    p = argparse.ArgumentParser(description="Course planner with DFS topological sort")
    p.add_argument("file", nargs="?", default="courses.json")
    p.add_argument("--limit", type=int, default=None, help="max courses per semester")
    return p.parse_args(argv)
  def main(argv=None):
    args = parse_args(argv)
    with open(args.file) as f:
        prereqs = json.load(f)
    try:
        order = topological_order(prereqs)
    except CycleError as e:
        print("Impossible plan, prerequisite cycle:", e)
        return 1
    if not is_valid_order(prereqs, order):
        print("internal error: invalid order")
        return 2
    print("Study order:", ", ".join(order))
    print()
    for i, sem in enumerate(plan_semesters(prereqs, args.limit), 1):
        print(f"Semester {i}: {', '.join(sem)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
