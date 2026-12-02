# Дана строка, надо проверить, можно ли переставить ее символы, чтобы получился палиндром.
# ABAABCC или ABA.

def is_palindrome_permutation(s: str) -> bool:
    count = {}

    for char in s:
        count[char] = count.get(char, 0) + 1

    odd_count = 0
    for freq in count.values():
        if freq % 2 == 1:
            odd_count += 1

    return odd_count <= 1

res = is_palindrome_permutation("ABAABCC")
print(res)
