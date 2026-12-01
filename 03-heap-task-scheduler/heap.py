class MaxHeap:
    def __init__(self, items=None):
        self.a = []
        if items:
            self.a = list(items)
            for i in range(len(self.a) // 2 - 1, -1, -1):
                self._sift_down(i)

    def __len__(self):
        return len(self.a)

    def peek(self):
        if not self.a:
            raise IndexError("heap is empty")
        return self.a[0]

    def insert(self, item):
        self.a.append(item)
        self._sift_up(len(self.a) - 1)

    def extract_max(self):
        if not self.a:
            raise IndexError("heap is empty")
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            self.a[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.a[parent] >= self.a[i]:
                break
            self.a[parent], self.a[i] = self.a[i], self.a[parent]
            i = parent

    def _sift_down(self, i):
        n = len(self.a)
        while True:
            left = 2 * i + 1
            right = left + 1
            largest = i
            if left < n and self.a[left] > self.a[largest]:
                largest = left
            if right < n and self.a[right] > self.a[largest]:
                largest = right
            if largest == i:
                break
            self.a[i], self.a[largest] = self.a[largest], self.a[i]
            i = largest


def heap_sort(items):
    a = list(items)
    n = len(a)

    def max_heapify(i, size):
        while True:
            left = 2 * i + 1
            right = left + 1
            largest = i
            if left < size and a[left] > a[largest]:
                largest = left
            if right < size and a[right] > a[largest]:
                largest = right
            if largest == i:
                return
            a[i], a[largest] = a[largest], a[i]
            i = largest

    for i in range(n // 2 - 1, -1, -1):
        max_heapify(i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        max_heapify(0, end)
    return a
