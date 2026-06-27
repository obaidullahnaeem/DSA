

class Node:
    def __init__(self, data):
        """
        Constructor to initialize a node.
        :param data: The value to store in this node.
        """
        self.data = data  # Store the value
        self.next = None  # Points to the next node (None by default)
        
        self.prev = None  ## for doubly







n1=Node(29)
n2=Node(30)
n1.next= n2  
print(n1.data) 
print(n1.next.data)  