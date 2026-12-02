# Алгоритм сортировки пузырьком

# Основная оптимизация пузырьковой сортировки заключается в использовании флага перестановок (swapped) для раннего выхода из цикла и сокращении зоны сравнения на каждой итерации.

# Время: O(n^2) или O(n) с флагом замены
# Память: O(1)
def bubble_sort(lst: list[int]) -> list[int]:
    n = len(lst)
    for i in range(n - 1):
        swapped = False    # флаг: были ли обмены на этом проходе
        for j in range(n - 1 - i):  # сокращение на i
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                swapped = True
        if not swapped: # обменов не было - значит отсортирован
            break
    return lst


a = [7, 5, -8, 0, 10, 1]
print(bubble_sort(a))
