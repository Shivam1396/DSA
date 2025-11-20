class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    
    if value < root.key:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.key) 
        inorder(root.right)


root = None
values = [100, 50, 30, 290, 18, 15, 12, 14, 300, 500]
for i in values:
    root = insert(root, i)

inorder(root)
