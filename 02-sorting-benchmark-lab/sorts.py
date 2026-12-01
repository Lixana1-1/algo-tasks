import random


def insertion_sort(arr):
    a = list(arr)
    for j in range(1, len(a)):
        key = a[j]
        i = j - 1
        while i >= 0 and a[i] > key:
            a[i + 1] = a[i]
            i -= 1
        a[i + 1] = key
    return a


def merge(left, right):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def merge_sort(arr):
    a = list(arr)
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))


def partition(a, lo, hi):
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return i + 1


def random_partition(a, lo, hi):
    r = random.randint(lo, hi)
    a[r], a[hi] = a[hi], a[r]
    return partition(a, lo, hi)


def _quick(arr, part):
    a = list(arr)
    stack = [(0, len(a) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo < hi:
            p = part(a, lo, hi)
            stack.append((lo, p - 1))
            stack.append((p + 1, hi))
    return a


def quick_sort(arr):
    return _quick(arr, random_partition)


def quick_sort_last_pivot(arr):
    return _quick(arr, partition)


def python_sorted(arr):
    return sorted(arr)


ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick (random pivot)": quick_sort,
    "quick (last pivot)": quick_sort_last_pivot,
    "sorted()": python_sorted,
}

SLOW = {"insertion": 5000, "quick (last pivot)": 3000}
