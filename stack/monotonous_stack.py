# Дан массив. Для каждого элемента нужно вернуть первый элемент справа, который больше текущего, если такого нет, то вернуть -1.
# [2, 5, 1, 3, 0, 4] Ответ: [5, -1, 3, 4, 4, -1]

def next_greater(nums: list[int]) -> list[int]:
    n = len(nums)
    stack = []
    result = [-1] * n

    for i in range(n - 1, -1, -1):
        #print("i =", i)
        while stack and stack[-1] <= nums[i]:
            #print("Достал элемент сверху", stack[-1])
            stack.pop()
            #print(stack)
        if stack:
            #print("Изменил result")
            result[i] = stack[-1]
            #print(result)
        stack.append(nums[i])
        #print("Добавил элемент", nums[i])
        #print(stack)

    return result


res = next_greater([2, 5, 1, 3, 0, 4])
print(res)
