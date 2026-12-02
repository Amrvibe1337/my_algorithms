# Быстрая сортировка Хоара через рекурсию

import random

# Глубина рекурсии: ~log n (опорный элемент делит массив примерно пополам).
# Время: O(n * log n) или O(n^2)
# Память: O(n * log n)
def quick_sort(lst: list[int]):
    if len(lst) > 1:
        x = lst[random.randint(0, len(lst) - 1)]
        low = [u for u in lst if u < x]
        eq = [u for u in lst if u == x]
        hi = [u for u in lst if u > x]
        lst = quick_sort(low) + eq + quick_sort(hi)

    return lst

a = [9, 5, -3, 4, 7, 8, -8]
a = quick_sort(a)
print(a)
