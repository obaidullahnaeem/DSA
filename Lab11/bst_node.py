class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# class BST:
    
#     def __init__(self):
#         self.root= None
    
    
#     def insert(self,data):

#         if self.root is None:
#             self.root=Node(data)


#         ### less then left data
#         if self.data<data:
#             self.root.left = Node(data)

#         ### greater right  insertion
#         if self.data>data:
#             self.root.right = Node(data)

#         ### equal data 
#         else:
#             self.root.right=BSTNode(data)

# l1=BST()
# l1.insert(50)