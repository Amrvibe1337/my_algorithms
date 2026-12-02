# Дан корень бинарного дерева и targetSum = 12. Нужно определить существует ли путь от корня до листа, сумма которого равна targetSum.


class TreeNode:
    def __init__(self, val = 0, left = None, right = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def has_path_sum(root: TreeNode, targetSum: int) -> bool:
    def dfs(node: TreeNode, curr_sum: int) -> bool:
        if node is None:
            return False

        curr_sum += node.val

        if node.left is None and node.right is None:
            return curr_sum == targetSum

        return dfs(node.left, curr_sum) or dfs(node.right, curr_sum)

    return dfs(root, 0)


# Кол-во узлов в дереве
def count_nodes(node: TreeNode) -> int:
    if node is None:
        return 0

    left = count_nodes(node.left)
    right = count_nodes(node.right)

    return left + right + 1


root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(1)
root.left.left = TreeNode(2)
root.left.right = TreeNode(4)
print(count_nodes(root))
print(has_path_sum(root, 12))

