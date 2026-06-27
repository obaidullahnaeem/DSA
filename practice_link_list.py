class Node:
    def __init__(self,data,nextptr=None):
        self.data=data   # values 
        self.next=nextptr ## memmory address of class  n1/n2
# n1=Node(15) 
# n2=Node(30) 
# n3=Node(45)
# n1.next=n2## manually set karna para ga ak ak  
# n2.next=n3 ## manually set karna para ga ak ak  

class LinkList:
    def __init__(self):
        self.head= None  ### address
        self.count=0
    
    def empty(self):
        if self.head is None :
            return False
        elif self.head<0: return False
        else: return True

    

    def display(self):
        current=self.head
        while current!= None:
            print(current.data,end=">>")
            current=current.next
       # print(current.data) # to check None
    def insertAtStart(self,x):
        new_node=Node(x)
        self.count+=1
        if self.head is None:
            self.head = new_node
            return
        new_node.next=self.head
        self.head=new_node
    def insertAtLast(self,data):
        new_node=Node(data)
        new_node.next=None
        current=self.head
        while current.next!=None:
            current=current.next
        current.next=new_node
        self.count+=1
        return self.display    
            
ll=LinkList()
ll.insertAtStart(14)
ll.insertAtStart(15)
ll.insertAtLast(0)
print(ll.display())





# n1=Node(15) 
# n2=Node(30) 
# n3=Node(45)
# ll=LinkList()
# ll.head=n1  ###[15/none] head first position

### TO CHANGE THE HEAD POSITION
# n2.next=ll.head # [30/n1] >[15/none]
# ll.head=n2   ## head first position
