# Сортировка слиянием

# Глубина рекурсии: log n
# Время: O(n * log n)
# Память: O(n)

# Функция слияния двух отсортированных списков
def merge_list(a, b):
    c = []
    N = len(a)
    M = len(b)

    i = 0
    j = 0
    while i < N and j < M:
        if a[i] <= b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1
    
    c += a[i:] + b[j:]
    return c

# Функция деления списка и слияния списков в общий отсортированный список
def split_and_merge_list(lst):
    N1 = len(lst) // 2
    lst1 = lst[:N1]
    lst2 = lst[N1:]

    if len(lst1) > 1:
        lst1 = split_and_merge_list(lst1)
    if len(lst2) > 1:
        lst2 = split_and_merge_list(lst2)

    return merge_list(lst1, lst2)


a = [9, 5, -3, 4, 7, 8, -8]
a = split_and_merge_list(a)
print(a)
