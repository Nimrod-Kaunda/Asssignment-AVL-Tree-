"""
AVL Tree: insertion with automatic balancing.

After every insertion the tree checks whether any node became unbalanced
(balance factor > 1 or < -1) and fixes it with rotations:
    Left-Left   -> right rotation
    Right-Right -> left rotation
    Left-Right  -> left rotation on left child, then right rotation
    Right-Left  -> right rotation on right child, then left rotation
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node else 0


def balance_factor(node):
    return height(node.left) - height(node.right) if node else 0


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(y):
    x = y.left
    t2 = x.right
    # rotate
    x.right = y
    y.left = t2
    # update heights (y first, it is now lower)
    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    y = x.right
    t2 = y.left
    # rotate
    y.left = x
    x.right = t2
    # update heights (x first, it is now lower)
    update_height(x)
    update_height(y)
    return y


def insert(root, key):
    # 1. Normal BST insertion
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root  # duplicates not allowed

    # 2. Update height of this node
    update_height(root)

    # 3. Check if this node became unbalanced
    bf = balance_factor(root)

    # Left-Left case
    if bf > 1 and key < root.left.key:
        return rotate_right(root)

    # Right-Right case
    if bf < -1 and key > root.right.key:
        return rotate_left(root)

    # Left-Right case
    if bf > 1 and key > root.left.key:
        root.left = rotate_left(root.left)
        return rotate_right(root)

    # Right-Left case
    if bf < -1 and key < root.right.key:
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root  # already balanced


def preorder(root):
    if root:
        print(root.key, end=" ")
        preorder(root.left)
        preorder(root.right)


def inorder(root):
    if root:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


if __name__ == "__main__":
    root = None
    for key in [10, 20, 30, 40, 50, 25]:
        root = insert(root, key)

    print("Preorder :", end=" ")
    preorder(root)
    print()
    print("Inorder  :", end=" ")
    inorder(root)
    print()
