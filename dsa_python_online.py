### dsa cource 
##            bio O
def get_squared_numbers(numbers):
    squared_numbers = []
    for n in numbers:
        squared_numbers.append(n * n)
    return squared_numbers

#           LINK LIST 
#1 ALLOCATION DOEST NEED SPACE 
#2 INSERTION IS EASIER 

#           DOUBLE LINK LIST 
#1 CAN TRAVEL BACKWARD (WE AHVE FORWARD AND BACKWARD ADDRESS)


# class Node:
#     def __init__(self, data=None, next=None):
#         self.data = data
#         self.next = next 
# class LinkedList:
#     def __init__(self):
#         self.head = None 
#     def insert_at_beginning(self, data):
#         node = Node(data, self.head)  ## memmory address
#         self.head = node    # points to node we made / now hold memmory address
#     def print(self):
#         if self.head is None:
#             print("Linked list is empty")
#             return

#         itr = self.head
#         llstr = ''
#         while itr:
#             llstr += str(itr.data) + '-->'
#             itr = itr.next
#         print(llstr)

# if __name__ == '__main__':
#     ll = LinkedList()
#     ll.insert_at_begining(5)
#     ll.insert_at_begining(89)
#     ll.print()        

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  ### address\connection 
# Creating nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)

# Linking nodes
node1.next = node2
node2.next = node3
node3.next = node4

# Setting the current starting point
head = node1

# Logic to add a new node (50) at the start
new_node = Node(50)   
new_node.next = head  ### address of node 1
head = new_node     ### new head /starting point
