# Дан массив чисел, отсортированный по неубыванию и число target. Найти первую и последнюю позицию вхождения числа target в массив.
# [2, 7, 7, 7, 7, 8, 9] target = 7


# Ищем последний хороший r = 0, l = len(nums) ответ в указателе l.
# Или ищем первый плохой l = -1, r = len(nums) - 1 ответ в указателе r.


# Поиск первого
def search_first(nums: list[int], target: int) -> int:
    l, r = -1, len(nums) - 1
    while r - l > 1:
        m = l + (r - l) // 2
        if nums[m] < target:
            l = m
        else:
            r = m
    return r if nums[r] == target else -1


# Поиск последнего
def search_last(nums: list[int], target: int) -> int:
    l, r = 0, len(nums)
    while r - l > 1:
        m = l + (r - l) // 2
        if nums[m] <= target:
            l = m
        else:
            r = m
    return l if nums[l] == target else -1


def search_range(nums: list[int], target: int) -> list[int]:
    # Обработка результатов
    if not nums:
        return [-1, -1]
    return [search_first(nums, target), search_last(nums, target)]


res = search_range([2, 7, 7, 7, 7, 8, 9], 7)
print(res)
