# Дана непустая строка, содержащая цифры от 2 до 9. Каждая цифра соответствует буквам на телефоне. Нужно вернуть все возможные комбинации букв.
# s = "24" Ответ: 9
# 1 none 2 abc 3 def
# 4 ghi  5 jkl 6 mno
# 7 pqrs 8 tuv 9 wxyz

from collections import deque

def generate_combinations(s: str) -> list[str]:
    phone_map = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno",
            "7": "pqrs", "8": "tuv", "9": "wxyz"
            }
    result = deque([""])
    
    while result and len(result[0]) < len(s):
        prefix = result.popleft()
        print(prefix)
        digit = s[len(prefix)]

        for letter in phone_map[digit]:
            result.append(prefix + letter)
            print(result)
    return list(result)

res = generate_combinations("24")
print(res)
