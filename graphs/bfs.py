# Дан граф и id двух пользователей, требуется найти число рукопожатий (кратчайший путь) между первым и вторым юзером.

from collections import deque, defaultdict

# Работа с очередью в BFS
# Время: O(n + m)
# Память: O(n)
def shortest_path(graph: dict[int, list[int]], start: int, end: int) -> int:
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        node, dist = queue.popleft()

        if node == end:
            return dist

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append((neighbor, dist + 1))
                visited.add(neighbor)
    return -1

# Преобразование графа из списка рёбер в список смежности (словарь)
def graph_from_edges(edges: list[list[int]]) -> dict[int, list[int]]:
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


edges = [[1, 2], [8, 1], [3, 2], [1, 3]]
# Преобразование графа из списка рёбер в список смежности (словарь)
graph = graph_from_edges(edges)
print(graph)
print(shortest_path(graph, 2, 8))
