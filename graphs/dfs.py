# Дан граф, таблица, лабиринт. Надо узнать, есть ли путь из 1 точки в 2 точку по узлам (клеткам), которые свободны. Двигаться можно только в 4 направления (вверх, вниз, вправо, влево)

start = [0, 0]
end = [10, 14]
# 0 - свободно, 1 - стена
graph = [
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
    [0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
]

def in_bounds(x: int, y: int, graph: list[list[int]]) -> bool:
    return 0 <= x < len(graph) and 0 <= y < len(graph[0])


# Работа со стеком в DFS
# Время: O(n + m)
# Память: O(n)
def has_path(graph: list[list[int]], start: list[int], end: list[int]) -> bool:
    stack = [(start[0], start[1])]
    visited = {(start[0], start[1])}
    
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while stack:
        row, col = stack.pop()

        if row == end[0] and col == end[1]:
            return True

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc

            if (in_bounds(new_row, new_col, graph)
                    and graph[new_row][new_col] == 0
                    and (new_row, new_col) not in visited):
                stack.append((new_row, new_col))
                visited.add((new_row, new_col))
                
    return False

print(has_path(graph, start, end))
