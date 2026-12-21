class BSTIterator:

    def __init__(self, root):
        self.nodes = []
        self.index = 0

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            self.nodes.append(node.val)
            inorder(node.right)

        inorder(root)

    def next(self):
        value = self.nodes[self.index]
        self.index += 1
        return value

    def hasNext(self):
        return self.index < len(self.nodes)
