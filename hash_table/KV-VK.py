# Дана строка, надо отсортировать её символы по частоте - от самых частых к редким. Например, строка BABBCBC. Ответ: BBBBCCA. Паттерн KV-VK (KeyValue - ValueKey)

def frequency_sort(s: str) -> str:
    # Этап 1: KV
    count =  {}
    for char in s:
        count[char] = count.get(char, 0) + 1

    # Этап 2: VK
    freq_list = [[] for _ in range(len(s) + 1)]
    for char, freq in count.items():
        freq_list[freq].append(char)

    # Этап 3: собираем результат с конца
    result = []
    for freq in range(len(freq_list) - 1, 0, -1):
        for char in freq_list[freq]:
            result.append(char * freq)
    
    return ''.join(result)

res = frequency_sort("BABBCBC")
print(res)
