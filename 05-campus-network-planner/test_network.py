import unittest
from network import BUILDINGS, CABLES, bellman_ford, kruskal, prim, dijkstra, path_to, total

NODES = list(BUILDINGS)


class NetworkTests(unittest.TestCase):
    def test_kruskal_total(self):
        mst, examined = kruskal(NODES, CABLES)
        self.assertEqual(len(mst), 5)
        self.assertEqual(total(mst), 15)
        self.assertEqual(examined, 6)

    def test_prim_matches_kruskal(self):
        for start in NODES:
            self.assertEqual(total(prim(NODES, CABLES, start)), 15)

    def test_total_cables(self):
        self.assertEqual(total(CABLES), 40)

    def test_dijkstra(self):
        dist, parent = dijkstra(NODES, CABLES, "A")
        self.assertEqual(dist["F"], 13)
        self.assertEqual(dist["C"], 3)
        self.assertEqual(path_to(parent, "F"), ["A", "C", "D", "E", "F"])

    def test_negative_weight_rejected(self):
        with self.assertRaises(ValueError):
            dijkstra(["a", "b"], [("a", "b", -1)], "a")

    def test_disconnected_graph(self):
        dist, _ = dijkstra(["a", "b", "c"], [("a", "b", 1)], "a")
        self.assertEqual(dist["c"], float("inf"))

    def test_bellman_ford_matches_dijkstra(self):
        dist, _ = dijkstra(NODES, CABLES, "A")
        self.assertEqual(bellman_ford(NODES, CABLES, "A"), dist)

    def test_mst_is_cheaper_than_all_cables(self):
        mst, _ = kruskal(NODES, CABLES)
        self.assertLess(total(mst), total(CABLES))


if __name__ == "__main__":
    unittest.main()
