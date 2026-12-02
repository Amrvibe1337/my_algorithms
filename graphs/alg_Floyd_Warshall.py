# Алгоритм Флойда (-Уоршелла) работает с и с отрицательными и с положительными весами графа для поиска кратчайшего пути между всеми парами вершин графа

import math


def floyd_warshall(V: list[list[float]]) -> tuple[list[list[float]], list[list[int]]]:
    """
    Алгоритм Флойда-Уоршелла.

    На вход — матрица смежности V (V[i][j] = вес ребра i→j или math.inf).
    Возвращает:
      dist — матрица кратчайших расстояний между всеми парами вершин
      P    — матрица предшественников для восстановления путей

    Время:  O(N³)
    Память: O(N²)
    """
    N = len(V)
    # Копируем вход, чтобы не мутировать исходную матрицу
    dist = [row[:] for row in V]
    # P[i][j] = j означает: «путь i→j — прямое ребро»
    # P[i][j] = k означает: «путь i→j проходит через k»
    P = [[j for j in range(N)] for _ in range(N)]

    for k in range(N):
        for i in range(N):
            for j in range(N):
                d = dist[i][k] + dist[k][j]
                if dist[i][j] > d:
                    dist[i][j] = d
                    P[i][j] = k

    return dist, P


def get_path(P: list[list[int]], u: int, v: int) -> list[int]:
    """
    Восстанавливает кратчайший путь от u до v по матрице предшественников P.

    Возвращает список вершин [u, ..., v].
    Если пути нет — возвращает [u] (недостижимо).
    """
    # База рекурсии: P[u][v] == v означает, что путь u→v прямой
    if u == v:
        return [u]
    if P[u][v] == v:
        return [u, v]

    pth = []
    # Иначе путь идёт через промежуточную вершину k
    k = P[u][v]
    left = get_path(P, u, k)    # [u, ..., k]
    right = get_path(P, k, v)   # [k, ..., v]
    pth = left[:-1] + right    # склеиваем без дублирования k
    pth.reverse()
    return pth


# --- Пример использования ---
V = [[0, 2, math.inf, 3, 1, math.inf, math.inf, 10],
     [2, 0, 4, math.inf, math.inf, math.inf, math.inf, math.inf],
     [math.inf, 4, 0, math.inf, math.inf, math.inf, math.inf, 3],
     [3, math.inf, math.inf, 0, math.inf, math.inf, math.inf, 8],
     [1, math.inf, math.inf, math.inf, 0, 2, math.inf, math.inf],
     [math.inf, math.inf, math.inf, math.inf, 2, 0, 3, math.inf],
     [math.inf, math.inf, math.inf, math.inf, math.inf, 3, 0, 1],
     [10, math.inf, 3, 8, math.inf, math.inf, 1, 0]]

dist, P = floyd_warshall(V)

start, end = 1, 4
path = get_path(P, end, start)
print(f"Путь {start} -> {end}: {path}")
print(f"Стоимость: {dist[end][start]}")
