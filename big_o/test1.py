import time
from collections import deque

N = 100_000

# list:  1.1272845268249512
# deque: 0.018196821212768555
# lst = [1, 2, 3, 4, 5]
# lst.append(6)   # O(1) — быстро
# lst.pop(0)      # O(n) — МЕДЛЕННО!
# pop(0) не просто «удаляет первый элемент». Python сдвигает все оставшиеся элементы на одну позицию влево, чтобы массив остался непрерывным в памяти

# list
lst = []
t = time.time()
for i in range(N):
    lst.append(i)
for _ in range(N):
    lst.pop(0)
print("list: ", time.time() - t)

# deque
d = deque()
t = time.time()
for i in range(N):
    d.append(i)
for _ in range(N):
    d.popleft()
print("deque:", time.time() - t)
