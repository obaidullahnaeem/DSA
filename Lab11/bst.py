from bst_node import BSTNode

class BST:
    
    def __init__(self):
        self.root= None
        self.size=0
    
    def insert(self, key):

        new_node = BSTNode(key)

        if self.root is None:
            self.root=new_node
            self.size=1 
            return 

        current = self.root
        while True:
            
            ### less then left data
            if current.key > key:
                if current.left is None:
                    current.left = new_node
                    self.size += 1
                    return
                current = current.left
            
            ### greater right  insertion
            elif current.key < key:
                if current.right is None:
                    current.right = new_node
                    self.size += 1
                    return
                current = current.right
            
            ### equal data  set to right side
            else:
                return

    def search(self, key):
        
        current = self.root
        
        while current is not None:
            if current.key == key:
                print("Key found in the BST>>", current.key)
                return True
            elif key< current.key:
                current = current.left
            else:
                current = current.right
        return False

    def inorder(self):
            
        if self.root is None:
            return 
        def inorder_helper(current):
            if current is None:
                return
            inorder_helper(current.left)
            print(current.key)
            inorder_helper(current.right)

        inorder_helper(self.root)

    
    def preorder(self):
        
        if self.root is None:
            return

        def preorder_helper(current):
            if current is None:
                return
            print(current.key)
            preorder_helper(current.left)
            preorder_helper(current.right)

        preorder_helper(self.root)


    def postorder(self):
        
        if self.root is None:
            return

        def postorder_helper(current):
            if current is None:
                return
            postorder_helper(current.left)
            postorder_helper(current.right)
            print(current.key)

        postorder_helper(self.root)




## for selfstudy class BSTNode:


    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
        self.size = 0
    
    def insert(self, key):
        new_node = BSTNode(key)

        if self.root is None:
            self.root = new_node
            self.size = 1 
            return 

        current = self.root
        while True:
            # less than: left insertion
            if current.key > key:
                if current.left is None:
                    current.left = new_node
                    self.size += 1
                    return
                current = current.left
            
            # greater than: right insertion
            elif current.key < key:
                if current.right is None:
                    current.right = new_node
                    self.size += 1
                    return
                current = current.right
            
            # equal data: ignore (no duplicates allowed in this BST)
            else:
                return

    def search(self, key):
        current = self.root
        
        while current is not None:
            if current.key == key:
                print("Key found in the BST>>", current.key)
                return True
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return False

    # --- Modified Traversal Functions ---

    def inorder(self, node):
        if node is None:
            return
        self.inorder(node.left)
        print(node.key, end=" ")
        self.inorder(node.right)
    
    def preorder(self, node):
        if node is None:
            return
        print(node.key, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    def postorder(self, node):
        if node is None:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(node.key, end=" ")


# ==========================================
# How to call the functions
# ==========================================

# 1. Initialize the tree
my_tree = BST()

# 2. Insert some values to build the tree
my_tree.insert(50)
my_tree.insert(30)
my_tree.insert(70)
my_tree.insert(20)
my_tree.insert(40)
my_tree.insert(60)
my_tree.insert(80)

# 3. Call the traversals by passing the root node directly
print("Pre-order Traversal (Root, Left, Right):")
my_tree.preorder(my_tree.root)
print("\n")  # Just adding a new line for clean output

print("In-order Traversal (Left, Root, Right):")
my_tree.inorder(my_tree.root)
print("\n")

print("Post-order Traversal (Left, Right, Root):")
my_tree.postorder(my_tree.root)
print("\n")

# 4. Test the search function
my_tree.search(40)