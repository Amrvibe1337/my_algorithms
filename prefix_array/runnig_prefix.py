# Дан массив. Нужно найти индекс такого элемента, что сумма всех элементов слева от него равна сумме всех элементов справа от него.
# 7 -1 4 10 5 5 Ответ: 3

def pivot_index(nums: list[int]) -> int:
    total_sum = sum(nums)
    prefix_sum = 0

    for i, num in enumerate(nums):
        suffix_sum = total_sum - prefix_sum - num
        if prefix_sum == suffix_sum:
            return i
        prefix_sum += num

    return -1


res = pivot_index([7, -1, 4, 10, 5, 5])
print(res)
