# Даны головы 2-ух отсортированных связанных списков. Нужно слить их в 1 отсортированный и вернуть его голову (указатель HEAD).
# 1 - 2 - 3
# 2 - 2 - 7 - 8
# Ответ: 1-2-2-2-3-7-8 Подсказка: НЕ НАДО создавать новый список, надо только изменить связи нужных узлов.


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

def merge(head1: Node, head2: Node) -> Node:
    dummy = Node(0, None)
    curr = dummy

    while head1 or head2:
        if head2 is None or (head1 is not None and head1.data <= head2.data):
            curr.next = head1
            head1 = head1.next
        else:
            curr.next = head2
            head2 = head2.next
        curr = curr.next

    return dummy.next


head1 = Node(1, Node(2, Node(3, None)))
head2 = Node(2, Node(2, Node(7, Node(8, None))))
head3 = merge(head1, head2)
vivod_nodes(head3)
