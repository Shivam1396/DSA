class PatientNode:
    def __init__(self, name, age, condition, priority):
        self.name = name
        self.age = age
        self.condition = condition
        self.priority = priority 
        self.left = None
        self.right = None

class PatientBinaryTree:
    def __init__(self):
        self.root = None
    def insert(self, root, name, age, condition, priority):
        new_node = PatientNode(name, age, condition, priority)
        if root is None:
            return new_node
        if priority < root.priority:
            root.left = self.insert(root.left, name, age, condition, priority)
        else:
            root.right = self.insert(root.right, name, age, condition, priority)
        return root
    def update_condition_by_priority(self, root, priority, new_condition):
        if root is None:
            return False
        if root.priority == priority:
            root.condition = new_condition
            return True
        elif priority < root.priority:
            return self.update_condition_by_priority(root.left, priority, new_condition)
        else:
            return self.update_condition_by_priority(root.right, priority, new_condition)
    def preorder(self, root):
        if root:
            print(f"Name: {root.name}, Age: {root.age}, Condition: {root.condition}, Priority: {root.priority}")
            self.preorder(root.left)
            self.preorder(root.right)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(f"Name: {root.name}, Age: {root.age}, Condition: {root.condition}, Priority: {root.priority}")
            self.inorder(root.right)
tree = PatientBinaryTree()
root = None
root = tree.insert(root, "Ananya", 29, "Fever", 3)
root = tree.insert(root, "Ahhaan", 40, "Chest Pain", 1)
root = tree.insert(root, "Surbhi", 34, "Headache", 4)
root = tree.insert(root, "Siddharth", 50, "Fracture", 2)

print("\n inorder Traversal:")
tree.inorder(root)

print("\n Preorder Traversal:")
tree.preorder(root)

tree.update_condition_by_priority(root, 4, "Migraine")

print("\n inorderTraversal after update:")
tree.inorder(root)
