# Дан массив целых чисел. Нужно найти позицию ладьи с максимальной суммой клеток подбоя.
#  1 5 1 -1
#  3 1 2 7
#  3 5 2 0
# Ладья на 2 строке 2 столбце дает максимальную сумму: 5+5+3+2+7=22

def max_rook_sum(board: list[list[int]]) -> int | None:
    n = len(board)
    m = len(board[0])
    
    rows_sum = [0] * n
    cols_sum = [0] * m
    for i in range(n):
        for j in range(m):
            val = board[i][j]
            rows_sum[i] += val
            cols_sum[j] += val
    
    max_sum = None
    for i in range(n):
        for j in range(m):
            curr_sum = rows_sum[i] + cols_sum[j] - 2 * board[i][j]
            if max_sum is None or curr_sum > max_sum:
                max_sum = curr_sum

    return max_sum

res = max_rook_sum([[1, 5, 1, -1],
                    [3, 1, 2, 7],
                    [3, 5, 2, 0]])
print(res)
