# Дан граф зависимости JIRA-задач. Нужно вернуть порядок задач, в котором их нужно делать, чтобы соблюсти все зависимости. Если образовался цикл, то вернуть пустой массив []. Топологический порядок (сортировка) и его поиск осуществляется с помощью алгоритма Канна.

from collections import deque, defaultdict


# Формирование представление ориентированного графа - списка смежности из списка рёбер
def directed_graph_from_edges(edges: list[list[str]]) -> dict[str, list[str]]:
    graph = defaultdict(list)   # При доступе к несущ-у ключу создается ключ со значением list
    for u, v in edges:
        graph[u].append(v)
    return graph


def build_indegree(graph: dict[str, list[str]]) ->  dict[str, int]:
    indegree = {}
    for node in graph:
        indegree.setdefault(node, 0)
        for nei in graph[node]:
            indegree[nei] = indegree.get(nei, 0) + 1
    return indegree


def kahn_topological_sort(graph: dict[str, list[str]]) -> list[str]:
    indegree = build_indegree(graph)
    print(indegree)
    queue = deque([node for node in indegree if indegree[node] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                queue.append(nei)

    if len(order) != len(indegree):
        return []

    return order

edges = [
    ["PROJ-1", "PROJ-2"],
    ["PROJ-1", "PROJ-3"],
    ["PROJ-2", "PROJ-4"],
    ["PROJ-3", "PROJ-4"],
]
graph1 = directed_graph_from_edges(edges)
print(graph1)
print(kahn_topological_sort(graph1))
print(graph1)
