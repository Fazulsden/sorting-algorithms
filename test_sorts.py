import random
from sorts import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort, heap_sort

random.seed(7)
cases = [[], [1], [2, 1], [3, 3, 3]] + [[random.randint(-50, 50) for _ in range(random.randint(0, 60))] for _ in range(200)]
for sort in (bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort, heap_sort):
    for case in cases:
        before = list(case)
        assert sort(case) == sorted(case), (sort.__name__, case)
        assert case == before, sort.__name__ + " changed its input"
    print(sort.__name__, "ok")
