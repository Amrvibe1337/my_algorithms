# Дан массив из 0 и 1 и число k. Разрешается заменить не более k нулей на единицы. Нужно найти максимальную длину подряд идущих последовательностей из единиц с учетом количества k разрешенных замен.
# Например, при k=2  1 0 1 0 1 0 1 1. Ответ: макс длина 6, т.к. после замены будет 1 0 1 1 1 1 1 1
# ПАТТЕРН: Пересекающиеся окна - crossed windows

def longest_ones_with_flips(nums: list[int], k: int) -> int:
    l = 0
    r = -1
    result = 0
    zeros_count = 0

    while l < len(nums):
        while r + 1 < len(nums) and (nums[r + 1] == 1 or zeros_count < k):
            if nums[r + 1] == 0:
                zeros_count += 1
            r += 1

        result = max(result, r - l + 1) # (r-l+1) - длина окна

        if nums[l] == 0:
            zeros_count -= 1
        l += 1
    
    return result

res = longest_ones_with_flips([1, 0, 1, 0, 1, 0, 1, 1], 2)
print(res)
