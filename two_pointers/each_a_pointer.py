# Даны 2 отсортированных массива. Нужно вернуть все их общие элементы.
# [0, 2, 4, 8, 8]
# [1, 2, 2, 7, 8, 8, 8]
# Ответ: [2, 8, 8]

# Время O(n + m)
# Память O(min(n, m)) - в худшем случае все элементы одного массива есть во втором массиве.
def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    p1 = 0
    p2 = 0
    result = []

    while p1 < len(nums1) and p2 < len(nums2):
        if nums1[p1] < nums2[p2]:
            p1 += 1
        if nums1[p1] > nums2[p2]:
            p2 += 1
        else:
            result.append(nums1[p1])
            p1 += 1
            p2 += 1
    return result

nums1 = [0, 2, 4, 8, 8]
nums2 = [1, 2, 2, 7, 8, 8, 8]
print(intersect(nums1, nums2))
