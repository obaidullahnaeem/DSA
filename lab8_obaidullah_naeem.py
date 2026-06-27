class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        # TODO : Remove element from the front
        if len(self.items)==0:return 
        else: self.items.pop(0)

    def front(self):
        # TODO : Return front element
        if len(self.items)==0:return 
        else: return self.items[0]
    
    def is_empty(self):
        # TODO : Check if queue is empty
        if len(self.items)==0:
            return True    
    def size(self):
        # TODO : Return number of elements
        return len(self.items)
    def print(self):
        return self.items

# Driver Program
q = Queue()

# TODO : Enqueue at least 5 elements
q.enqueue(69)
print(q.print())

q.enqueue(3)
print(q.print())

q.enqueue(6)
print(q.print())

q.enqueue(5)
print(q.print())

q.enqueue(1)
print(q.print())

# TODO : Print front element
print(q.front())

# TODO : Dequeue two elements
q.dequeue()
print(q.print())

# TODO : Print queue size
print(q.size())

# TODO : Check if queue is empty
print(q.is_empty())

lst=[1,2,3]
# print(lst.pop(0))
# print(lst)


#task2
class QueueUsingStacks: 
    def __init__(self): 
        self.stack1 = [] 
        self.stack2 = []
    def enqueue(self , item): 
        # TODO: Push element into stack1
        self.stack1.append(item)
    def dequeue ( self ) : 
    # TODO : Implement dequeue using stack1 and stack2
        while len(self.stack1)>0: ### if stack 1 has 1,2,3
            a=self.stack1.pop() ### it will pop last element like 3 then 2 then 1
            self.stack2.append(a)  ### then append at same time 3 then 2 then 1
        return self.stack2[-1] ##last element is returned which is infact the first 
    def print(self) :
        return self.stack1,self.stack2  

# Driver Program
q2 = QueueUsingStacks()
q2.enqueue(69)
print(q2.print())
q2.enqueue(3)
print(q2.print())
q2.enqueue(6)
print(q2.print())       
q2.enqueue(5)
print(q2.print())   
q2.enqueue(1)
print(q2.print())   
print(q2.dequeue())
print(q2.print())
