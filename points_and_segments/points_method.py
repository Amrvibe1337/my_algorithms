# Дан массив отрезков. Каждый отрезок - это бронирование переговорки с точки начала и конца. Нужно вернуть минимальное число переговорных комнат, чтобы все встречи могли состояться. Переговорку можно занять в тот же момент, когда она освободилась.
# segments = [[2, 5], [1, 3], [2, 4]] . Ответ: 3


def count_meeting_rooms(segments: list[list[int]]) -> int:
    # Превращаем отрезки в точки
    points = []
    for seg in segments:
        points.append([seg[0], +1])
        points.append([seg[1], -1])

    points.sort()

    max_rooms = 0
    curr_rooms = 0
    for point in points:
        curr_rooms += point[1]
        max_rooms = max(max_rooms, curr_rooms)

    return max_rooms

res = count_meeting_rooms([[2, 5], [1, 3], [2, 4]])
print(res)
