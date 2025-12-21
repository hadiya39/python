# return max depth of a binary tree
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def max_depth(root):
    if root is None:
        return 0
    return max(max_depth(root.left), max_depth(root.right)) + 1


# TREE CREATION (THIS IS THE TREE)
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)

print("Max depth =", max_depth(root))
