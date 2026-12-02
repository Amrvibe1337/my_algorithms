# Дана строка, содержащая только круглые скобки одного вида. Нужно проверить, является ли данная последовательность правильной.
# "()(())" Ответ: True
# "()))" False
# "((()" False

def is_valid(s: str) -> bool:
    balance = 0

    for char in s:
        if char == '(':
            balance += 1
        else:
            balance -= 1

        if balance < 0:
            return False
    return balance == 0
        
    

