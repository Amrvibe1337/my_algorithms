# Алгоритм Дейкстры — это алгоритм нахождения кратчайшего пути от одной вершины графа до всех остальных вершин. Он работает только с неотрицательными весами ребер.

# ВАРИАНТ 1 с использованием модуля heapq
# Время: O(E*log V) , где E - кол-во ребер, V - кол-во вершин
# Память: O(V + E) 
import heapq

def dijkstra_v1(graph: dict[str, dict[str, int]], start: str) -> dict[str, int]:
    # Инициализация словаря для хранения расстояний
    # до каждой вершины. Сначала все расстояния бесконечны.
    distances = {vertex: float("inf") for vertex in graph}

    # Расстояние до начальной вершины равно 0
    distances[start] = 0
    
    # Создаём приоритетную очередь для хранения вершин и их расстояний.
    priority_queue = [(0, start)]   # по умолчанию это min-heap

    while priority_queue:
        # Извлекаем вершину с наименьшим расстоянием из очереди.
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # Если текущее расстояние до вершины уже больше, чем сохраненное расстояние, игнорируем её.
        if current_distance > distances[current_vertex]:
            continue

        # Рассмотрим все соседние вершины текущей вершины
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            # Если найдем более короткий путь до соседа, обновим расстояние
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
        
    return distances


# ВАРИАНТ 2
# Время: O(V^2)
# Память: O(V^2)
import math

def arg_min(T: list[float], S: set[int]) -> int:
    amin = -1
    m = math.inf
    for i, t in enumerate(T):
        if t < m and i not in S:
            m = t
            amin = i
    return amin


def dijkstra_v2(D: tuple[tuple[float]], start: int = 0) -> tuple[list[float], list[int]]:
    # start - индекс - стартовая вершина (по умолчанию 0, нумерация с нуля) 
    N = len(D)  # число вершин графа
    T = [math.inf] * N  # последняя строка таблицы
    T[start] = 0    # нулевой вес для стартовой вершины
    
    S = {start}    # множетсво просмотренных вершин
    M = [-1] * N    # Оптимальные связи между вершинами
    M[start] = start
    
    v = start
    while v != -1:  # цикл, пока не просмотрим все вершины
        for j, dw in enumerate(D[v]):   # перебираем всех соседей вершины v 
            if j not in S:
                w = T[v] + dw
                if w < T[j]:
                    T[j] = w
                    M[j] = v    # связываем вершину j с v 
                    
        v = arg_min(T, S)
        if v >= 0:
            S.add(v)

    return T, M


def build_path(parents: list[int], start: int, end: int) -> list[int]:
    """
    Восстанавливает кратчайший путь от start до end

    parents[v] - вершина, из которой мы пришли в v 
    parents[start] - должен быть равен start или -1, это признак начала

    Возвращает список вершин в порядке от start до end
    Если путь не существует - вернет [].
    """
    # Если end недостижим (родитель не установлен) - пути нет
    if parents[end] == -1 and end != start:
        return []

    # Идем от end назад к start, собирая вершины
    path = []
    current = end
    while current != start:
        path.append(current)
        current = parents[current]

        if len(path) > len(parents):
            return []

    path.append(start)  # добавляем стартовую вершину
    path.reverse()  # разворачиваем: было [end, ..., start], стало [start, ..., end]
    return path



# Пример использования:
# ВАРИАНТ 1
print("ВАРИАНТ 1")
graph = {
    'A': {'B': 4, 'C': 7},
    'B': {'A': 4, 'D': 2, 'E': 8},
    'C': {'A': 7, 'D': 2, 'E': 5},
    'D': {'B': 2, 'C': 2, 'E': 1,'F': 4},
    'E': {'C': 5, 'D': 1, 'F': 11},
    'F': {'B': 8, 'D': 4, 'E': 11}
}

result = dijkstra_v1(graph, "A")
print("Кратчайшее расстояние до каждой вершины:")
for vertex, distance in result.items():
    print(f"До вершины {vertex}: {distance}")


# ВАРИАНТ 2 с матрицей смежности
print("\nВАРИАНТ 2")
D = ((0, 3, 1, 3, math.inf, math.inf),
     (3, 0, 4, math.inf, math.inf, math.inf),
     (1, 4, 0, math.inf, 7, 5),
     (3, math.inf, math.inf, 0, math.inf, 2),
     (math.inf, math.inf, 7, math.inf, 0, 4),
     (math.inf, math.inf, 5, 2, 4, 0))

start, end = 2, 5
T, M = dijkstra_v2(D, start)
print("Расстояние:", T)
print("Родители:", M)

path = build_path(M, start, end)
if path:
    print(f"Путь {start} -> {end}: " + " -> ".join(map(str, path)))
    print(f"Стоимость: {T[end]}")
else:
    print(f"Путь {start} -> {end} не существует")
