import json
import unittest
from planner import CycleError, is_valid_order, kahn_order, plan_semesters, topological_order


COURSES = {
    "Prog101": [],
    "Math101": [],
    "Math201": ["Math101"],
    "DataStruct": ["Prog101"],
    "Algo": ["DataStruct", "Math201"],
}


class PlannerTests(unittest.TestCase):
    def test_order_respects_prerequisites(self):
        order = topological_order(COURSES)
        pos = {c: i for i, c in enumerate(order)}
        for course, needs in COURSES.items():
            for p in needs:
                self.assertLess(pos[p], pos[course])
        self.assertEqual(len(order), 5)

    def test_cycle_detected(self):
        with self.assertRaises(CycleError) as ctx:
            topological_order({"a": ["c"], "b": ["a"], "c": ["b"]})
        cycle = ctx.exception.cycle
        self.assertEqual(cycle[0], cycle[-1])
        self.assertEqual(set(cycle), {"a", "b", "c"})

    def test_self_loop(self):
        with self.assertRaises(CycleError):
            topological_order({"a": ["a"]})

    def test_semesters(self):
        sems = plan_semesters(COURSES)
        self.assertEqual(sems[-1], ["Algo"])
        self.assertEqual(sum(len(s) for s in sems), 5)

    def test_semester_limit(self):
        sems = plan_semesters(COURSES, max_per_semester=1)
        self.assertTrue(all(len(s) <= 1 for s in sems))
        self.assertEqual(sum(len(s) for s in sems), 5)
        done = set()
        for s in sems:
            for c in s:
                self.assertTrue(all(p in done for p in COURSES[c]))
            done.update(s)

    def test_kahn_matches_validity(self):
        self.assertTrue(is_valid_order(COURSES, kahn_order(COURSES)))

    def test_kahn_detects_cycle(self):
        with self.assertRaises(CycleError):
            kahn_order({"a": ["b"], "b": ["a"]})

    def test_deep_chain_has_no_recursion_error(self):
        chain = {i: [i - 1] if i else [] for i in range(5000)}
        self.assertTrue(is_valid_order(chain, topological_order(chain)))

    def test_invalid_order_rejected(self):
        self.assertFalse(is_valid_order(COURSES, ["Algo", "Prog101", "Math101", "Math201", "DataStruct"]))


if __name__ == "__main__":
    unittest.main()
