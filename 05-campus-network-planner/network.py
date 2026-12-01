import heapq

BUILDINGS = {
    "A": "Server Room",
    "B": "Lab 1",
    "C": "Lab 2",
    "D": "Hall 1",
    "E": "Hall 2",
    "F": "Library",
}

CABLES = [
    ("A", "B", 4),
    ("A", "C", 3),
    ("B", "C", 2),
    ("B", "D", 7),
    ("C", "D", 5),
    ("C", "E", 8),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3),
]


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def adjacency(nodes, edges):
    adj = {n: [] for n in nodes}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj


def kruskal(nodes, edges):
    uf = UnionFind(nodes)
    chosen = []
    examined = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        examined += 1
        if uf.union(u, v):
            chosen.append((u, v, w))
            if len(chosen) == len(nodes) - 1:
                break
    return chosen, examined


def prim(nodes, edges, start):
    adj = adjacency(nodes, edges)
    seen = {start}
    heap = [(w, start, v) for v, w in adj[start]]
    heapq.heapify(heap)
    chosen = []
    while heap and len(seen) < len(nodes):
        w, u, v = heapq.heappop(heap)
        if v in seen:
            continue
        seen.add(v)
        chosen.append((u, v, w))
        for x, wx in adj[v]:
            if x not in seen:
                heapq.heappush(heap, (wx, v, x))
    return chosen


def dijkstra(nodes, edges, source):
    for _, _, w in edges:
        if w < 0:
            raise ValueError("Dijkstra needs non-negative weights")
    adj = adjacency(nodes, edges)
    dist = {n: float("inf") for n in nodes}
    parent = {source: None}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent


def path_to(parent, target):
    if target not in parent:
        return None
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


def total(edges):
    return sum(w for _, _, w in edges)


def bellman_ford(nodes, edges, source):
    dist = {n: float("inf") for n in nodes}
    dist[source] = 0
    for _ in range(len(nodes) - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
            if dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
                changed = True
        if not changed:
            break
    return dist
