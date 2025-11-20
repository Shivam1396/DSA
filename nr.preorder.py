

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def preorder_non_recursive(root):
    if not root:
        return

    stack = [root]
    while stack:
        node = stack.pop()
        print(node.key, end=" ")

      
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print("Non-Recursive Preorder Traversal:")
preorder_non_recursive(root)
