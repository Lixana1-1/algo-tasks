import itertools
from dataclasses import dataclass, field
from heap import MaxHeap


@dataclass(order=True)
class Task:
    priority: int
    order: int = field(compare=True)
    name: str = field(compare=False)
    arrival: int = field(compare=False, default=0)


class HeapScheduler:
    def __init__(self):
        self._heap = MaxHeap()
        self._counter = itertools.count()

    def __len__(self):
        return len(self._heap)

    def add(self, name, priority, arrival=0):
        task = Task(priority, -next(self._counter), name, arrival)
        self._heap.insert(task)

    def run_next(self):
        return self._heap.extract_max()


class SortedListScheduler:
    def __init__(self):
        self._tasks = []
        self._counter = itertools.count()

    def __len__(self):
        return len(self._tasks)

    def add(self, name, priority, arrival=0):
        self._tasks.append(Task(priority, -next(self._counter), name, arrival))
        self._tasks.sort()

    def run_next(self):
        return self._tasks.pop()
