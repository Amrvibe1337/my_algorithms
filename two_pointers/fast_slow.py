# Задача 1
# Дан массив чисел. Нужно без создания нового массива перенести в конец все нули.
# [0, 1, 0, 0, 3, 12, 2] Ответ: [1, 3, 12, 2, 0, 0, 0]


# Время O(n)
# Память O(1) - только на переменные
def move_zeros(nums: list[int]) -> list[int]:
    slow = 0
    fast = 0

    while fast < len(nums):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
        fast += 1

    return nums


print("Задача 1")
nums = [0, 1, 0, 0, 3, 12, 2]
print(move_zeros(nums))


# Время O(n)
# Память O(1) - только на переменные
# Задача 2. Дан массив символов с пробелами. Заменить все подряд идущие пробелы на 1 пробел in-place, без создания нового массива.
def replace_spaces(chars: list[str]) -> list[str]:
    slow = 0
    fast = 0
    n = len(chars)
    prev_is_space = False

    while fast < n:
        if chars[fast] != ' ':
            chars[slow] = chars[fast]
            slow += 1
            prev_is_space = False
        else:
            if not prev_is_space:
                # Первый пробел в серии (или ведущий)
                chars[slow] = ' '
                slow += 1
                prev_is_space = True
            # иначе — пропускаем, prev_is_space остаётся True 
        fast += 1

    del chars[slow:]
    return chars      


print("Задача 2")
chars = [" ", " ", "h", "i", " ", " ", " ", "!", " "]
# Ответ: [' ', 'h', 'i', ' ', '!', ' ']
print(replace_spaces(chars))
