

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def preorder_recursive(root):
    if root:
        print(root.key, end=" ")
        preorder_recursive(root.left)
        preorder_recursive(root.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print("Recursive Preorder Traversal:")
preorder_recursive(root)
