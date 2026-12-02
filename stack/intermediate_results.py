# Дана последовательность из скобок 4 видов. Нужно проверить, что каждая открывающаяся скобка имеет соответствующую закрывающую того же типа скобку в правильном порядке (т.е. открывающаяся скобка до закрывающей).
# True  ()<[{}]>
# False ()) или ((
# ПАТТЕРН: Стек промежуточных результатов - stack of intermediate result

def is_valid(s: str) -> bool:
    stack = []  # Храним только открытые скобки, которым пока еще не нашли закрывающуюся скобку данного типа.
    mapping = {'{': '}', '(': ')', '[': ']', '<': '>'}

    for char in s:
        if char in mapping:
            # char - открывающаяся скобка
            stack.append(char)
        elif len(stack) == 0:
            # char - закрывающаяся скобка и стек пуст (значит нет открытых скобок)
            return False
        else:
            # char - закрывающаяся скобка и в стеке есть элементы
            last_char = stack.pop()
            if mapping[last_char] != char:
                return False

    return len(stack) == 0


res = is_valid("([")
print(res)
