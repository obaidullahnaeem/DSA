class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def inorder(self, result=None):
        if result is None:
            result = []
        
        # Left, Root, Right
        if self.left:
            self.left.inorder(result)
        result.append(self.value)
        if self.right:
            self.right.inorder(result)
            
        return result

    def preorder(self, result=None):
        if result is None:
            result = []
            
        # Root, Left, Right
        result.append(self.value)
        if self.left:
            self.left.preorder(result)
        if self.right:
            self.right.preorder(result)
            
        return result

    def postorder(self, result=None):
        if result is None:
            result = []
            
        # Left, Right, Root
        if self.left:
            self.left.postorder(result)
        if self.right:
            self.right.postorder(result)
        result.append(self.value)
        
        return result
    