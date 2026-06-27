# preorder
# root  left right
def preorder(root):
    if root is None:
        return
    print(root.val)
    preorder(root.left)
    preorder(root.right)

# inorder
# left root right
def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.val)
    inorder(root.right)
## data is sorted when do binary tree 
##  3 5 66789


# postorder  
# left right root
def postorder(root):
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val)

### size , sum , height of a tree  important qs 
def size(root):
    if root is None:
        return 0
    return 1 + size(root.left) + size(root.right)

## BINARY TREE 
class Node:
    def __init__(self, v):
        self.val = v
        self.left = None
        self.right = None
if __name__ == "__main__":
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.right = Node(6)

    # print("Preorder Traversal:")
    # preorder(root)

    # print("\nInorder Traversal:")
    # inorder(root)

    # print("\nPostorder Traversal:")
    # postorder(root)

    # print("\nSize of the tree:", size(root))


### BINARY SEARCH TREE 

# class BSTNode:
#     def __init__(self, v):
#         self.root= None   



### deeletion
# for duplication choose right side most smallest val 

## NUM OF NODES 
# 1st level 1st 2**0
#  2nd level 2**1 
# 3rd level 2**3 
# add all of them so gometric series   2**(num of levels)  for max nodes 
## insertion / deletion/searching is of log (num of levels)
# special case : if tree is skewed  its n , data only moves one branch towards right 


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def find_min(node):
    while node.left:
        node = node.left
    return node

def get_successor(self):
        current = self.right
        while current and current.left:
            current = current.left
        return current

def delete(root, key):
    if root is None:
        return root

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        # Case 1 & 2: One or no child
        if root.left is None:
            return root.right  ## if last element return none
        elif root.right is None:
            return root.left

        # Case 3: Two children
        temp = find_min(root.right)
        root.data = temp.data
        root.right = delete(root.right, temp.data)

    return root



# 1. If node is NULL:
#        return NULL

# 2. If key < node.data:
#        node.left = delete(node.left, key)

# 3. Else if key > node.data:
#        node.right = delete(node.right, key)

# 4. Else (node found):

#        Case A: No child
#               return NULL

#        Case B: One child
#               return child

#        Case C: Two children
#               successor = min(node.right)
#               node.data = successor.data
#               node.right = delete(node.right, successor.data)

# 5. return node




class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


    def get_successor(self):
        current = self.right
        while current and current.left:
            current = current.left
        return current
    
#1 right tree - left tree >>>  to check balance 
#                                15                   EXAMPLE 1 
#                               /  \
#                              10           balance factor -1 

#                                15                   EXAMPLE 2
#                               /  \
#                              10
#                             /             balance factor -2  (unbalanced)
#                            5  


## balance factor = height of left subtree - height of right subtree
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1  # height of the node
    def get_height(self, node):
        if not node:
            return 0
        return node.height
    def balance_factor(self, node):
        if not node:
            return 0
        return self.get_height(node.right) - self.get_height(node.left)  # balance factor
    
    def preOrderTraversal(self, node):
        if node is None:
            return
        print(node.data, end=", ")
        self.preOrderTraversal(node.left)
        self.preOrderTraversal(node.right)