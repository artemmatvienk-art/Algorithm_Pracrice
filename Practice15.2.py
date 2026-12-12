from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def bfs(self):
        queue = deque([self.root])

        while queue:
            node = queue.popleft()
            print(node.data, end=" ")

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    def height(self, node):
        if node is None:
            return 0

        return 1 + max(self.height(node.left), self.height(node.right))


tree = BST()

tree.root = Node(55)
tree.root.left = Node(33)
tree.root.right = Node(68)
tree.root.left.left = Node(2)
tree.root.left.right = Node(49)

print("BFS:")
tree.bfs()

print("\nВисота:", tree.height(tree.root))
