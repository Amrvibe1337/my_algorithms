# Дан рюкзак вместимостью W (=6) и список предметов, каждый предмет имеет стоимость и размер.
# Нужно вернуть максимальную суммарную стоимость предметов, которые можно сложить в рюкзак.
# Каждый предмет можно положить ровно 1 раз.

def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for weight in range(capacity + 1):
            if weights[i - 1] <= weight:
                dp[i][weight] = max(
                        dp[i - 1][weight],
                        dp[i - 1][weight - weights[i - 1]] + values[i - 1]
                        )
            else:
                dp[i][weight] = dp[i - 1][weight]

    return dp[n][capacity]


# Время: O(n * w), n - число предметов, w - вместимость рюкзака
# Память: O(w), w - длина массива
# Оптимизированная версия, храним только последнюю строку
def optimized_knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    dp = [0] * (capacity + 1)
    
    for i in range(len(weights)):
        weight = weights[i]
        value = values[i]

        for w in range(capacity, weight - 1, -1):
            dp[w] = max(
                    dp[w],
                    dp[w - weight] + value
                    )
    return dp[capacity]

weights = [1, 2, 3]
values  = [6, 10, 12]
capacity = 5

print(knapsack(weights, values, capacity))
