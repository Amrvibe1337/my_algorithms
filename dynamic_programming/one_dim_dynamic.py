# ЗАДАЧА 1
# Дано число N, обозначающее число ступенек. На каждом шаге можно подняться на одну или две ступени. Нужно вернуть кол-во различных способов забраться до последней ступени.

N = 3

def climb_stairs(n: int) -> int:
    dp = [0] * (n+1)

    dp[0] = 1
    dp[1] = 1

    for i in range(2, n+1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

print(climb_stairs(N))

def climb_stairs2(n: int) -> int:
    prev1 = 1
    prev2 = 1 

    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    return prev1

print(climb_stairs2(N))


# ЗАДАЧА 2
# Дан массив nums. Нужно найти максимальную сумма чисел, если нельзя суммировать 2 соседних.
def max_sum_no_adjacent(nums: list[int]) -> int:
    prev = 0    # максимальная сумма до предыдущего элемента
    curr = 0    # максимальная сумма до текущего элемента
    for num in nums:
        prev, curr = curr, max(curr, prev + num)
    return curr

nums = [1, 3, 1, 1, 8, 1]
print(max_sum_no_adjacent(nums))
