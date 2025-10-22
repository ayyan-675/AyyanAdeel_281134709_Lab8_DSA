class BSTNode:
    def __init__(self, key, data=None):
        self.key = key
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
        self.size = 0
    def insert(self, key, data=None):
        new_node = BSTNode(key, data)
        if self.root is None:
            self.root = new_node
            self.size += 1
            return
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right
            else:
                current.data = data  
                return
        self.size += 1

    def search(self, key):
        current = self.root
        while current:
            if key == current.key:
                return current
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def getParent(self, key):
        parent = None
        current = self.root
        while current:
            if key == current.key:
                return parent
            elif key < current.key:
                parent = current
                current = current.left
            else:
                parent = current
                current = current.right
        return None

    def inorder(self):
        result = []
        stack = []
        current = self.root
        while stack or current:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.key)
            current = current.right
        return result

    def preorder(self):
        result = []
        if not self.root:
            return result
        stack = [self.root]
        while stack:
            current = stack.pop()
            result.append(current.key)
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)
        return result

    def postorder(self):
        result = []
        if not self.root:
            return result
        stack1 = [self.root]
        stack2 = []
        while stack1:
            node = stack1.pop()
            stack2.append(node)
            if node.left:
                stack1.append(node.left)
            if node.right:
                stack1.append(node.right)
        while stack2:
            result.append(stack2.pop().key)
        return result

    def height(self):
        if not self.root:
            return 0
        queue = [(self.root, 1)]
        max_height = 0
        while queue:
            node, level = queue.pop(0)
            max_height = max(max_height, level)
            if node.left:
                queue.append((node.left, level + 1))
            if node.right:
                queue.append((node.right, level + 1))
        return max_height

    def delete(self, key):
        parent = None
        current = self.root
        while current and current.key != key:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right
        if current is None:
            return  
        if current.left and current.right:
            succ_parent = current
            succ = current.right
            while succ.left:
                succ_parent = succ
                succ = succ.left
            current.key = succ.key
            current.data = succ.data
            current = succ
            parent = succ_parent
        child = current.left if current.left else current.right
        if parent is None:
            self.root = child
        elif parent.left == current:
            parent.left = child
        else:
            parent.right = child
        self.size -= 1


def main():
    bst = BST()
    while True:
        print("\n=== Iterative BST Menu ===")
        print("1. Insert Node")
        print("2. Delete Node")
        print("3. Search Node")
        print("4. Inorder Traversal")
        print("5. Preorder Traversal")
        print("6. Postorder Traversal")
        print("7. Get Parent of Node")
        print("8. Tree Height")
        print("9. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            key = int(input("Enter key to insert: "))
            bst.insert(key)
        elif choice == '2':
            key = int(input("Enter key to delete: "))
            bst.delete(key)
        elif choice == '3':
            key = int(input("Enter key to search: "))
            node = bst.search(key)
            print(f"Node found: {node.key}" if node else "Node not found")
        elif choice == '4':
            print("Inorder:", bst.inorder())
        elif choice == '5':
            print("Preorder:", bst.preorder())
        elif choice == '6':
            print("Postorder:", bst.postorder())
        elif choice == '7':
            key = int(input("Enter key to find parent: "))
            parent = bst.getParent(key)
            print(f"Parent of {key}: {parent.key}" if parent else "No parent (root or not found)")
        elif choice == '8':
            print("Height:", bst.height())
        elif choice == '9':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
