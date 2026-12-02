# segment - отрезок => метод отрезков
# Дан массив отрезков. Надо объединить все пересекающиеся отрезки и вернуть результат.
# segments = [[2, 4], [1, 3], [5, 6], [6, 7]]
# Ответ: [[1, 4], [5, 7]]

def is_overlapping(a: list[int], b: list[int]) -> bool:
    return max(a[0], b[0]) <= min(a[1], b[1])

def merge_two(a: list[int], b: list[int]) -> list[int]:
    return [min(a[0], b[0]), max(a[1], b[1])]

def merge(segments: list[list[int]]) -> list[list[int]]:
    # сортировка
    segments.sort()
    # Инициализация
    result = [segments[0]]

    for i in range(1, len(segments)):
        # проход по остальным отрезкам
        last = result[-1]
        current = segments[i]

        if is_overlapping(last, current):
            result[-1] = merge_two(last, current)
        else:
            result.append(current)
    
    return result

res = merge([[2, 4], [1, 3], [5, 6], [6, 7]])
print(res)
