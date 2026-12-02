# Алгоритм сортировки вставками

# Время: O(n) или O(n^2)
# Память: O(1)
def insert_sort(lst: list[int]) -> list[int]:
    n = len(lst)
    for i in range(1, n):
        for j in range(i, 0, -1):
            print(i, j)
            if lst[j] < lst[j - 1]:
                lst[j], lst[j - 1] = lst[j - 1], lst[j]
                print(lst)
            else:
                break
    return lst


def classic_insert_sort(lst: list[int]) -> list[int]:
    for i in range(1, len(lst)):
        key = lst[i]              # запоминаем вставляемый элемент
        j = i - 1
        while j >= 0 and lst[j] > key:
            lst[j + 1] = lst[j]   # сдвигаем вправо
            j -= 1
        lst[j + 1] = key          # ставим key на место
    return lst


a = [-3, 5, 0, -8, 1, 10]
print(classic_insert_sort(a))
