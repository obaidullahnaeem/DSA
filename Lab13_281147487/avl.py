# avl.py

class Node:
    def __init__(self, key):
        self.key = key  ### data
        self.left = None
        self.right = None
        self.height = 1

def height(node):
    return node.height if node else 0

def get_balance(node):
    
    if node:
        return height(node.left) - height(node.right)
    return 0

def update_height(node):
    if node:
        node.height = 1 + max(height(node.left), height(node.right))

def rotate_right(z):
    y=z.left   ### y saved 
    z.left=y.right   ## t2 fixed on z left 
    y.right=z     ## y right fixed on z
    update_height(z)
    update_height(y)
    return y  ## new root

def rotate_left(z):
    y= z.right   ### y saved
    z.right= y.left   ## t2 fixed on z right
    y.left=z     ## y left fixed on z
    update_height(z)
    update_height(y)
    return y  ## new root


# root = Node(10)
# node20 = Node(20)
# node30 = Node(30)

# root.right = node20
# node20.right = node30

# update_height(node30) # Height 1
# update_height(node20) # Height 2
# update_height(root)   # Height 3

# print(f"Original Root: {root.key}")
# print(f"Initial Right Child: {root.right.key}")

# new_root = rotate_left(root)

# # 5. Verify results
# print(f"\nNew Root after rotate_left: {new_root.key}") # Should be 20
# print(f"New Left Child: {new_root.left.key}")         # Should be 10
# print(f"New Right Child: {new_root.right.key}")       # Should be 30




def insert(node, key):
    # --- Step 1: Standard BST insert ---
    if node is None:
        return Node(key)
    
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # no duplicates

    # --- Step 2: Update height ---
    update_height(node)

    # --- Step 3: Rebalance ---
    bf = get_balance(node)

    # LL
    if bf == 2 and get_balance(node.left) >= 0:
        return rotate_right(node)

    # LR
    if bf == 2 and get_balance(node.left) < 0:
        node.left = rotate_left(node.left)
        return rotate_right(node)

    # TODO : RR case
    if bf == -2 and get_balance(node.right) <= 0:
        return rotate_left(node)

    # TODO : RL case
    if bf == -2 and get_balance(node.right) > 0:
        node.right = rotate_right(node.right)
        return rotate_left(node)


    return node

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(f"{root.key}(bf={get_balance(root)})", end=" ")
    inorder(root.right)



if __name__ == "__main__":
    root = None
    keys = [10, 20, 30, 25, 5, 15, 1]
    
    for k in keys:
        print(f"\nAfter inserting {k}:")
        root = insert(root, k)   ### initially root none after each insertion its updated 
        inorder(root)
        print() 