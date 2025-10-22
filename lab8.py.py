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

    def Insert(self, key, data=None):
        new_node = BSTNode(key, data)
        if not self.root:
            self.root = new_node
            self.size += 1
            return

        current = self.root
        while True:
            if key < current.key:
                if not current.left:
                    current.left = new_node
                    self.size += 1
                    return
                current = current.left
            elif key > current.key:
                if not current.right:
                    current.right = new_node
                    self.size += 1
                    return
                current = current.right
            else:
                current.data = data
                return

    def delete(self, key):
        parent = None
        current = self.root
        while current and current.key != key:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        if not current:
            return None

        if not current.left and not current.right:
            if current == self.root:
                self.root = None
            elif current == parent.left:
                parent.left = None
            else:
                parent.right = None

        elif current.left and not current.right:
            if current == self.root:
                self.root = current.left
            elif current == parent.left:
                parent.left = current.left
            else:
                parent.right = current.left

        elif not current.left and current.right:
            if current == self.root:
                self.root = current.right
            elif current == parent.left:
                parent.left = current.right
            else:
                parent.right = current.right

        else:
            successor_parent = current
            successor = current.right
            while successor.left:
                successor_parent = successor
                successor = successor.left

            current.key = successor.key
            current.data = successor.data

            if successor_parent.left == successor:
                successor_parent.left = successor.right
            else:
                successor_parent.right = successor.right

        self.size -= 1
        return current

    def search(self, key):
        current = self.root
        while current:
            if current.key == key:
                return current
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def Inorder(self):
        stack = []
        current = self.root
        result = []

        while stack or current:
            if current:
                stack.append(current)
                current = current.left
            else:
                current = stack.pop()
                result.append(current.key)
                current = current.right
        
        print("Inorder traversal:", result)

    def Preorder(self):
        stack = [self.root]
        result = []
        
        while stack:
            current = stack.pop()
            if current:
                result.append(current.key)
                stack.append(current.right)
                stack.append(current.left)

        print("Preorder traversal:", result)

    def Postorder(self):
        if not self.root:
            print("Postorder traversal:", [])
            return

        stack1 = [self.root]
        stack2 = []
        result = []

        while stack1:
            current = stack1.pop()
            stack2.append(current)
            if current.left:
                stack1.append(current.left)
            if current.right:
                stack1.append(current.right)

        while stack2:
            result.append(stack2.pop().key)

        print("Postorder traversal:", result)

    def getParent(self, key):
        if not self.root or self.root.key == key:
            return None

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

    def Height(self):
        if not self.root:
            return 0
        queue = [(self.root, 1)]
        max_height = 0

        while queue:
            current, level = queue.pop(0)
            max_height = max(max_height, level)

            if current.left:
                queue.append((current.left, level + 1))
            if current.right:
                queue.append((current.right, level + 1))

        return max_height


bst = BST()
bst.Insert(8)
bst.Insert(3)
bst.Insert(5)
bst.Insert(6)
bst.Insert(7)
bst.Insert(1)
bst.Insert(13)
bst.Insert(4)

print("Inorder traversal")
bst.Inorder()

print("Preorder traversal")
bst.Preorder()

print("Postorder traversal")
bst.Postorder()

print("Search")
found = bst.search(6)
print("Found" if found else "Not found")

print("Parent of 6")
parent = bst.getParent(6)
if parent:
    print(f"Parent of 6 is {parent.key}")
else:
    print("No parent found")
