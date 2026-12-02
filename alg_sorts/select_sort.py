# Алгоритм сортировки выбором

# Время: O(n^2)
# Память: O(1)
def select_sort(lst: list[int]) -> list[int]:
    n = len(lst)
    for i in range(n - 1):
        m = lst[i]   # запоминаем минимальное значение
        p = i    # запоминаем индекс минимального значения
        for j in range(i + 1, n):
            if m > lst[j]:
                m = lst[j]
                p = j

        if p != i:  # обмен значениями, если был найден минимальный не в i-й позиции
            t = lst[i]
            lst[i] = lst[p]
            lst[p] = t
    return lst


a = [-3, 5, 0, -8, 1, 10]
print(select_sort(a))
