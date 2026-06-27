# class SinglyLinkedList:

# singly_linked_list.py

from node import Node  # Import the Node class from node.py

class SinglyLinkedList:
    def __init__(self):
        """
        Constructor to initialize the linked list.
        The list starts with a head pointer set to None.
        """
        self.head = None


    def is_empty(self):
        """
        Check if the linked list is empty.
        :return: True if empty, False otherwise
        """
        # pass  # TODO: Implement logic
        if self.head is None:  ### no head node avaliable hence listempty== true
            return True
        else:
            return False


    def append(self, data):
        """
        Add (append) a new node at the end of the list. done
        :param data: Value to insert at the end done 
        """
        #pass  # TODO: Implement logic
        current= self.head
        new_node=Node(data) 
        if self.head is None:  ### no other data earlierly 
            self.head=new_node
        else:
            while current.next is not None:  ## start from head and moveon transverse
                ###  stop when .next is none or end  
                current=current.next
            current.next=new_node   
        # Hint: Traverse until the last node and attach the new one.


    def insert(self, index, data):
        """
        Insert a new node at a specific index (position) in the list.
        :param index: Position to insert (0 = beginning)
        :param data: Value to insert
        Example: insert(2, 50) inserts 50 at position 2
        """
        #pass  # TODO: Implement logic
        new_node=Node(data)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        if self.head is None:  ### no other data earlierly 
            self.head=new_node
        current=self.head
        
        for node in range(index-1):  
            if current is None or current.next is None:  ### only possible when out of range
                raise IndexError("Index out of range")
            current=current.next
        new_node.next=current.next ## connect new node with next
        current.next=new_node  ## current connected with last node  

    def pop(self, index=None):
        """
        Remove and return a node from the list.
        :param index: Position to remove.
        If None, remove from the end.
        Example: pop(0) removes head, pop() removes last node
        """
        #pass  # TODO: Implement logic
        # Hint: If index is None, remove the last node
        ## empty list , first index , last index 
        
        if self.head is None:  
            raise IndexError("List is empty")
        
        current=self.head
        if self.head.next==None : ## first index
            ans=self.head.data
            self.head=None
            return ans

        if index is None:  ### index not given 
            ## first index
            if self.head.next==None : 
                ans=self.head.data
                self.head=None
                return ans
            ## last index remove
            while current.next.next is not None: ## stop at the second last node
                current=current.next
            value=current.next.data
            current.next=None  ### remove/detach the last node
            return value
        
        else: ## index given 

## first index remove
            if index==0:
                val=self.head.data
                self.head=self.head.next
                return val
 ## specified index remove
            for node in range(index-1):   ## stop before target for connection
                if current.next is None:  ### if index is out of range /  help loop
                    raise IndexError("Index out of range")
                current=current.next
            if current.next is None:  ## target node dont exist 
                    raise IndexError("Index out of range")
            val=current.next.data  
            current.next=current.next.next  ## connection with next of target node  
            return val


    def remove_at_index(self, index):
        """
        Delete the node at the specified index without returning data.
        :param index: 0-based position of the node to remove.

        Steps:
        1. If index == 0, move head to head.next.
        2. Otherwise, traverse to the node BEFORE the target index.
        3. Update its .next to skip over the node being removed.
        4. Raise IndexError if index is out of range.
        """
        # pass  # TODO: Implement logic
        if self.head is None:  
            raise IndexError("List is empty")
        
        current=self.head

## first index remove
        if index==0:
            self.head=self.head.next
            return
 ## specified index remove
        for node in range(index-1):   ## stop before target for connection
            if current.next is None:  ### if index is out of range /  help loop
                raise IndexError("Index out of range")
            current=current.next
        if current.next is None:  ## target node dont exist 
                raise IndexError("Index out of range")
        current.next=current.next.next  ## connection with next of target node


    def search(self, data):
        """
        Search for the first node containing the specified data.
        :param data: Value to search for.
        :return: Index of the first node with the value, or -1 if not found.
        """
        # pass  # TODO: Implement logic
        current=self.head
        index = 0
        while current is not None:
            if current.data==data:

                return index       
            current=current.next
            index += 1
        return -1  ### if data not found in list
    def display(self):
        """
        Traverse the linked list from the head node and print each node's data
        in order, ending with None.

        Example:
        10 -> 20 -> 30 -> None
        """
        current = self.head
        while current is not None:
            print(current.data, end=" -> ") ## end dont let move to next line 
            current=current.next
        print("None")
if __name__ == "__main__":
    linked_list = SinglyLinkedList ()  # --- Append ---
    linked_list . append (10)
    linked_list . append (20)
    linked_list . append (30)
    linked_list . append (40)
    linked_list . append (50)
    linked_list . display ()    # Expected : 10 -> 20 -> 30 -> 40 -> 50 -> None

    # --- Insert ---
    linked_list . insert (0 , 5) # Insert at beginning
    linked_list . display ()
    ### Expected : 5 -> 10 -> 20 -> 30 -> 40 -> 50 -> None

    linked_list . insert (3 , 25) # Insert in the middle
    linked_list . display ()
    ### Expected : 5 -> 10 -> 20 -> 25 -> 30 -> 40 -> 50 -> None

    # --- Search ---
    pos = linked_list . search (25)
    print ("25 found at index :" , pos) # Expected : 3

    pos = linked_list . search (99)
    print ("99 found at index :" , pos) # Expected : -1     # --- Pop ---

    val = linked_list .pop () # Remove last node
    print (" Popped :" , val)
    linked_list . display ()

    # --- Remove at index ---
    linked_list . remove_at_index (0) # Remove head
    linked_list . display ()

    # --- is_empty ---
    print (" Is empty ?" , linked_list . is_empty ()) # Expected : False