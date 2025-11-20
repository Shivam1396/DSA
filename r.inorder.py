

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def inorder_recursive(root):
    if root:
        inorder_recursive(root.left)
        print(root.key, end=" ")
        inorder_recursive(root.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print("Recursive Inorder Traversal:")
inorder_recursive(root)
