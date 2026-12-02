# Дан корень дерева. Найти диаметр дерева - наибольшее число путей между любыми 2-мя узлами.


class TreeNode:
    def __init__(self, val = 0, left = None, right = None) -> None:
        self.val = val
        self.left = left
        self.right = right

# Кол-во узлов в дереве
def count_nodes(node: TreeNode) -> int:
    if node is None:
        return 0

    left = count_nodes(node.left)
    right = count_nodes(node.right)

    return left + right + 1


def find_diameter(node: TreeNode) -> int:
    diameter = 0

    def dfs(node: TreeNode) -> int:
        if node is None:
            return 0
        
        left = dfs(node.left)
        right = dfs(node.right)
        
        # Обновляем внешнее значение диаметра
        nonlocal diameter
        diameter = max(diameter, left + right)
        
        # Возвращаем наверх высоту поддерева - максимальное число узлов обоих поддеревьев, 
        # включая сам узел, т.е. +1
        return max(left, right) + 1

    dfs(node)
    return diameter
                   

root = TreeNode(1)
root.left = TreeNode(2)

root.left.left = TreeNode(3)
root.left.left.left = TreeNode(5)

root.left.right = TreeNode(4)
root.left.right.right = TreeNode(6)

print(find_diameter(root))

