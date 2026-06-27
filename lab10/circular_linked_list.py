# circular_linked_list.py

from node import Node

class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.count=0

    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:  # Check if list is empty
            self.head = new_node
            new_node.next = self.head  # Point to itself to make it circular
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head
        self.count += 1

    def insert_begin(self, data):
        new_node = Node(data)
        if not self.head:
            self.head=new_node
            new_node.next=self.head
            self.count+=1
            return
        current=self.head
        while current.next!=self.head:
            current=current.next
        new_node.next=self.head
        current.next=new_node
        self.head=new_node
        self.count+=1

    def insert_after(self, target, data):
        new_node = Node(data)
        current = self.head
        for node in range(target-1):  ## stop before target for connection
            if current is None:
                raise IndexError("Index out of range")
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.count+=1

    def delete_node(self, key):  ## key is the val to check
        current=self.head
        for i in range(self.count):
            if current.data==key:
                break
            current=current.next
            if current is None:
                raise IndexError("Index out of range")
        current.data=current.next.data
        current.next=current.next.next
        self.count-=1

    def search(self, key): ## value to search 
        current=self.head
        for i in range(self.count):
            if current.data == key:
                return current.data
            current=current.next
        print("Not found")

    def reverse(self):
        current = self.head
        lst=[]
        for i in range(self.count):
            lst.append(current.data)
            current=current.next
        lst.reverse()
        current=self.head
        for i in lst:
            print(i,end=" ")
            

    def display(self):
        current = self.head
        for i in range(self.count):
            print(current.data,end=" ")
            current=current.next

    def count_nodes(self):
        return self.count

    def clear(self):
        self.head = None
        self.count=0