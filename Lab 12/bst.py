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
                return current
            elif key< current.key:
                current = current.left
            else:
                current = current.right
        return None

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
    
    # def inorder(self,rooty):
    #     if rooty is None:
    #         return
    #     self.inorder(rooty.left)
    #     print(rooty.key)
    #     self.inorder(rooty.right)
    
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

    def find_min(self,node):
        current = node
        while current.left is not None:
            current = current.left
        return current
    def min_deletion(self,node):
        current = node
        while current.left is not None:
            current = current.left
            print("smallest value ",current.key)
            current = None
            print("smallest value deleted")
        return



    def deletion(self,current,val):
        
        ##  empty tree
        if self.root is None : 
            print( "Tree is empty")
            return 
        
        # if val == self.root.key :
        #     self.root = None
        #     return self.root.key

        if not self.search(val):  ## value exist or not
            print("Value dont exists in the tree")
            return  ## break function

        ### find
        if current is None :
            return

        if current.key < val :  ##  greater move right
            current.right = self.deletion(current.right, val)
            return current

        if current.key > val :  ##  smaller move left 
            current.left = self.deletion(current.left, val)
            return current
        
        ### one child 
        if current.left is None :
            temp=current.right ### to connect 
            current = None 
            return temp    #### connection 
    
        if current.right is None :
            temp= current.left   
            current = None 
            return temp    #### connection 
        
        #### two child   connect current.right smallest val 
        ## this works with duplication and withput duplication casses
            
        temp = self.find_min(current.right)  ## find smallest value in right subtree
        current.key = temp.key  
        current.right= self.deletion(current.right, temp.key)  
        return current




