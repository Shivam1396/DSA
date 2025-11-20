

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def inorder_non_recursive(root):
    stack = []
    current = root

    while True:
        if current:
            stack.append(current)
            current = current.left
        elif stack:
            current = stack.pop()
            print(current.key, end=" ")
            current = current.right
        else:
            break


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print("Non-Recursive Inorder Traversal:")
inorder_non_recursive(root)
