class Stack:
    def __init__(self):
        self.stack = []
        
    def solve(self, line):    
        for ele in line:
            if ele.isdigit():
                self.stack.append(int(ele))
            elif ele == "+":
                self.stack.append(self.stack.pop() + self.stack.pop())
            elif ele == "-":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a - b) 
            elif ele == "*":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a * b)
            elif ele == "/":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(int(a / b)) # Integer division to avoid floats
                
    def top(self):
        if len(self.stack) == 0:
            return None
        return self.stack[-1]   

# Testing Task 1
c = Stack()
c.solve('52+83-*4/')
print("Task 1 Result:", c.top())
print("-" * 30)

### TASK 2
while True:
    ask = input("\nENTER 1 FOR INPUT RESTRICTED\n"
                "ENTER 2 FOR OUTPUT RESTRICTED\n"
                "ENTER 0 FOR NORMAL QUEUE\n"
                "ENTER q FOR QUITTING THE PROGRAM\n"
                "Choice: ")
    if ask == 'q':
        break
        
    elif ask == '1':        
        print("\n--- INPUT RESTRICTED DEQUE ---")
        class IDeque:
            def __init__(self):
                self.deque = []
            def insertfront(self, data):
                self.deque.insert(0, data)
            def deletefront(self):
                if len(self.deque) == 0:
                    return None
                return self.deque.pop(0)
            def deleteRear(self):
                if len(self.deque) == 0:
                    return None
                return self.deque.pop()  
                
        d = IDeque()
        while True:
            # Fixed: changed variable name 'input' to 'user_choice' to avoid shadowing
            user_choice = input("\n1: Insert Front, 2: Delete Front, 3: Delete Rear, q: Back\nChoice: ")
            if user_choice == 'q':
                break
            elif user_choice == '1': # Fixed: matching string '1' instead of integer 1
                data = int(input("Enter front data: ")) 
                d.insertfront(data) 
            elif user_choice == '2': 
                print("Deleted Front:", d.deletefront()) # Fixed: removed extra argument
            elif user_choice == '3':
                print("Deleted Rear:", d.deleteRear()) # Fixed: case-sensitivity typo
            else:
                print("Invalid input")
                break          
       
    elif ask == '2':   
        print("\n--- OUTPUT RESTRICTED DEQUE ---")    
        class ODeque: # Fixed: added missing colon
            def __init__(self):
                self.deque = []
            def insertfront(self, data):
                self.deque.insert(0, data)
            def insertrear(self, data):
                self.deque.append(data)
            def deletefront(self):
                if len(self.deque) == 0:
                    return None
                return self.deque.pop(0)
                
        d2 = ODeque()  
        while True:
            user_choice = input("\n1: Insert Front, 2: Insert Rear, 3: Delete Front, q: Back\nChoice: ")
            if user_choice == 'q':
                break
            elif user_choice == '1':
                data = int(input("Enter front data: ")) 
                d2.insertfront(data) 
            elif user_choice == '2': 
                data = int(input("Enter back data: ")) 
                d2.insertrear(data) 
            elif user_choice == '3':
                print("Deleted Front:", d2.deletefront())
            else:
                print("Invalid input")  
                break          
                
    elif ask == '0':
        print("\n--- NORMAL QUEUE ---")
        class Queue:
            def __init__(self):
                self.deque = []
            def insertrear(self, data):
                self.deque.append(data)
            def deleteFront(self):
                if len(self.deque) == 0:
                    return None
                return self.deque.pop(0)
                
        que = Queue()
        while True:
            user_choice = input("\n1: Enqueue, 2: Dequeue, q: Back\nChoice: ")
            if user_choice == 'q':
                break
            elif user_choice == '1':
                data = int(input("Enter data: "))
                que.insertrear(data)    
            elif user_choice == '2':
                print("Dequeued:", que.deleteFront())
            else:
                print("Invalid input")  
                break    

### TASK 3 
class Process:
    def __init__(self, name, time):
        self.name = name
        self.time = time
        self.next = None

class CPU_Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.running_time = 5
        
    def enqueue(self, process):   
        process.next = None # Reset next pointer to avoid cycles
        if self.head is None:
            self.head = self.tail = process 
        else:
            self.tail.next = process
            self.tail = process
            
    def dequeue(self):            
        if self.head is None:
            return None
        removed = self.head  
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        removed.next = None        
        return removed
    
    def is_empty(self):
        return self.head is None
    
    # Added missing display method to prevent crashes
    def display(self):
        if self.is_empty():
            print("Queue is empty.")
            return
        temp = self.head
        print("Current Queue: ", end="")
        while temp:
            print(f"[{temp.name}({temp.time}s)]", end=" -> ")
            temp = temp.next
        print("None")
    
    def run(self):
        print("\n--- Running Scheduler ---")
        while not self.is_empty(): 
            current = self.dequeue()  
            print(f"RUNNING {current.name} FOR {self.running_time} SECONDS (Remaining: {current.time}s)")
             
            if current.time > self.running_time:
                current.time -= self.running_time 
                self.enqueue(current) ### Re-enqueue back to tail
            else: 
                print(f"-> {current.name} COMPLETED") 
            # Fixed: Removed "current = current.next" as it breaks loop mechanics here

cpu = CPU_Queue()
while True:
    print("\n--- CPU SCHEDULER MENU ---")
    print(" 1 TO ADD A TASK")
    print(" 2 TO DELETE A TASK")
    print(" r TO RUN SCHEDULER ")
    print(" q TO QUIT THE PROGRAM")
    ask = input("ENTER YOUR CHOICE: ")
    
    if ask == 'q':
        break
    elif ask == '1':
        name = input("NAME OF THE PROCESS: ")
        time = int(input("TIME: "))
        p = Process(name, time)
        cpu.enqueue(p)
    elif ask == '2':
        print("DELETING THE CURRENT PROCESS")
        cpu.display() 
        cpu.dequeue() 
    elif ask == 'r':
        cpu.run()
    else:
        print("INVALID INPUT")