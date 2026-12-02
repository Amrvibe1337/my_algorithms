# 1) Найти узел по середине односвязного списка за один проход.
# 2) Развернуть массив за один проход

class Node:
    def __init__(self, data: int, next):
        self.data = data
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head = None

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
        

sngle_list = SinglyLinkedList()
head = Node(1, Node(2, Node(3, Node(4, None))))
sngle_list.head = head

print(middle(head).data)
new_first = reverse(head)
print(new_first.data)
print(new_first.next.data)
print(new_first.next.next.data)
print(new_first.next.next.next.data)
print(new_first.next.next.next.next)
