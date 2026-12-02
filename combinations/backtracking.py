# Дан число n. Нужно сгенерировать все правильные скобочные последовательности из n пар скобок одного типа.
# n = 2. Ответ: "(())", "()()"

from collections import deque

def generate_brackets(n: int) -> list[str]:
    q = deque([("", 0, 0)])

    while q and len(q[0][0]) < 2 * n:
        prefix, open_used, close_used = q.popleft()

        if open_used < n:
            q.append((prefix + "(", open_used + 1, close_used))
        if close_used < open_used:
            q.append((prefix + ")", open_used, close_used + 1))

    return [prefix for prefix, _, _ in q]

res = generate_brackets(2)
print(res)
