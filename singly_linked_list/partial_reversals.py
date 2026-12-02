# Дана голова односвязного списка и надо проверить, является ли список палиндромом.
# 1 - 2 - 3 - 2 - 1 Ответ: True
# ПАТТЕРН: техника частичных разворотов

class Node:
    def __init__(self, data, next):
        self.data = data
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head = None

def vivod_nodes(head: Node) -> None:
    while head:
        print(head.data, end=" ")
        head = head.next
    print()

# Поиск среднего элемента в односвязном списке
def middle(head: Node) -> Node:
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

# Разворот односвязного списка
def reverse(head: Node) -> Node:
    prev = None
    curr = head
    while curr:
        tmp = curr
        curr = curr.next
        tmp.next = prev
        prev = tmp
    return prev

# Проверка на палиндром
def is_palindrome(head: Node) -> bool:
    first_half_end = middle(head)
    second_half_begin = reverse(first_half_end)
    p1, p2 = head, second_half_begin
    while p2:
        if p1.data != p2.data:
            return False
        p1 = p1.next
        p2 = p2.next
    return True

head = Node(1, Node(2, Node(3, Node(2, Node(1, None)))))
res = is_palindrome(head)
print(res)
