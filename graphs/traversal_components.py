# Дан неориентированный граф в виде набора рёбер. Надо найти количество компонент связности в графах, вывести их количество и их список вершин каждой компоненты.


from collections import defaultdict, deque

# Формирование представление графа - списка смежности из списка рёбер
def built_graph(edges: list[list[int]]) -> tuple[dict[int, list[int]], set[int]]:
    graph = defaultdict(list)   # При доступе к несущ-у ключу создается ключ со значением list
    vertices = set()
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        vertices.add(u)
        vertices.add(v)

    return graph, vertices

# Поиск в ширину BFS
def bfs(start: int, graph: dict[int, list[int]], visited: set[int]) -> None:
    queue = deque([start])
    visited.add(start)
    while queue:
        node = queue.popleft()
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                queue.append(nei)

def count_connected_components(edges: list[list[int]]) -> tuple[list[int], int]:
    graph, vertices = built_graph(edges)

    visited = set()
    print(graph)
    print(vertices)
    components = 0
    components_list = []
    
    for node in vertices:
        if node not in visited:
            before = set(visited)
            bfs(node, graph, visited)
            # visited - множество, изменится внутри ф-ии bfs (добавятся новые вершины 
            #   из другой компонент связности)
            components += 1
            components_list.append(visited - before)

    return components_list, components


# Время: O(n + m)
# Память: O(n), где n - кол-во вершин, а m - кол-во рёбер
edges1 = [[1, 2], [8, 1], [3, 2], [1, 3]]
res1 = count_connected_components(edges1)
print(res1[0])
print(res1[1])

edges2 = [[1, 2], [2, 3], [10, 11], [11, 12]]
res2 = count_connected_components(edges2)
print(res2[0])
print(res2[1])
