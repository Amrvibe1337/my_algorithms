# Дан отсортированный массив и число target. Нужно вернуть позиции 2-ух чисел, которые дают в сумме target.

# Время O(n)
# Память O(1) - только на переменные
def two_sum(nums: list[int], target: int) -> list[int]:
    l = 0
    r = len(nums) - 1

    while l < r:
        curr_sum = nums[l] + nums[r]

        if curr_sum == target:
            return [l, r]
        elif curr_sum > target:
            r -= 1
        else:
            l += 1
    return [-1, -1]


nums = [-2, 1,  6, 9, 12, 21]
target = 18
print(two_sum(nums, target))
