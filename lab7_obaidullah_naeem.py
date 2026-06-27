 ### Task 1
class Array:
    def __init__(self):
        self.arr = []
    def insert(self, index, value):
        self.arr.insert(index,value)### this is a built in function
    def delete(self, index):
        if index< len(self.arr) and 0<=index:  ### consition so user dont give out of range index
            self.arr.pop(index)   
        else:
            print("Index out of range")  
    def search ( self , value ) :
        for ele in range(len(self.arr)):
            if self.arr[ele] == value:
                return ele
            else:
                print("Value not found")
                return -1
    def update ( self , index , value ) :
        if index< len(self.arr) and 0<=index:  ### ### condition for index
            self.arr[index] = value
        else:
            print("Index out of range")
    
    def display(self):   
        print(self.arr)    
    
    def size ( self ) :   
        return len(self.arr)
a = Array ()
a.insert(0, 10)
a.insert(1,13)
a.display() 
a.insert(2, 3)
a.insert(3, 17)
a.insert(4, 8)
a.display()
print("Size of the array:", a.size())
a.display() 
a.delete(1)
a.display() 
a.search(3)
a.display() 
a.update(2, 20)
a.display() 

### Task 2 
class Stack:  ## LIFO
    def __init__(self):
        self.stack = []
    def push(self, item):
        return self.stack.append(item)  ###add element at the end of the list
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty,cant pop element")
        else:
            return self.stack.pop()
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty, cant peek element")
        else:
            return self.stack[-1]
    def is_empty(self):
        if len(self.stack) < 1:
            return True
        else :
            print("Stack is not empty")
            return False
    def size(self):
        ans=len(self.stack)
        return ans
# Driver Code
s = Stack()
# TODO : Push elements
s.push(10)
s.push(20)
s.push(30)
# TODO : Print top element
print("Top element>> ", s.peek())
# TODO : Pop elements
s.pop()
# TODO : Print stack size
print("Stack size>> ", s.size())

##task 3 
def find_max(arr):
    high=arr[0]
    for ele in range(1,len(arr)):
        if arr[ele]>high:
            high=arr[ele]
    return high
numbers = [5, 12, 8, 20, 3]
print(find_max(numbers))
#### ans 2       
# Trace
## high is set to 5 , then for loop runs from index 1 to 4
## iteration 1  is 12 greater then 5 if then set high to 12 
## iteration 2 is 8 greater then 12 if then set high to 12
## iteration 3 is 20 greater then 12 if then set high to 20
## iteration 4 is 3 greater then 20 if then set high to 20
## return the updated high 

### ans 3
## time complexity is "O(n)" ,  cuz one for loop O(n) with if condition o(1)
####

### Task 4
def reverse_array(arr):
    stack=[]
    for ele in arr:
        stack.append(ele)
    reversed_arr=[]
    for i in range(len(arr)):
        reversed_arr.append(stack.pop())
        print("old stack:", stack)
        print("reversed array:", reversed_arr)
    return reversed_arr
arr = [1 , 2 , 3 , 4 , 5]
print(reverse_array(arr))    

## time complexity is "O(n)" 
#   one for loop O(n) 
# print and return and append and pop operation O(1)

