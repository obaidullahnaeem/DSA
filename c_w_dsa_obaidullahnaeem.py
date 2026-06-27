from abc import abstractmethod


class Person(object):
    def __init__(self):
        pass

    # def __str__(self):
    #     return f"Name: {self.name}, Age: {self.age}"

class point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
   ### for not direct acess to x and y we can use getter method    
    def get_x(self):
        return self.x
    def get_y(self):
        return self.y
    def print(self):  ## self is given for reference of object 
        print(f"X: {self.x}\nY: {self.y}")  
p1= point(2,3) ### local variable p1 is created
# p1.print()            

class person():
    count=0
    @abstractmethod  ### revision of abstract method 
    def set_data(self,x):
        person.count+=1
        self.name=x
pone=person()
pone.set_data("Obaid")
ptwo=person()  
ptwo.set_data("Naeem")
# print(person.count)      ## due to abstract 


#  
# ### Composition   todo 
# ### Aggregation     Engine car 
# class B(object):
#     pass
# class A(object):
#     def __init__(self,b):
#         self.b= b
# b=B()
# a=A(b)

# ## shallow copy 

# ## Association (communication btw 2 variables)
# ## e.g patient and doc 2 seprate classes , teacher and student relation 
# class B(object):
#     def __init__(self):
#         self.var="hello"
# class A(object):
#     def usses(self,b):
#         print(b.var)
# ### unified modern language class diagram 


# ## function overriding 
# # polymorphic behaviour

class A:
    def display(self):
        print("Class A")
class B:
    def display(self):
        print("Class B")
class C(A):
    def display(self):
        print("Class C")
        super().display()
class D(C,B):
    def display(self):
        super().display()        
# c=C()
# c.display()
# print(C.mro())
d=D()
# d.display()
# print(D.mro())               


class A:
    def display(self):
        print("Class A")
class B(A):
    def display(self):
        print("Class B")
class C(A):
    def display(self):
        print("Class C")
c=C()
c.display()



# class A:
#     def display(self):
#         print("Class A")
# class B:
#     def display(self):
#         print("Class B")
# class C:
#     def display(self):
#         print("Class C")

# class D:
#     def display(self):
#         print("Class D")        
# d=D()
# d.display()
# print(d.mro())      


# class Person:     #  to represent data 
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#     def __repr__(self):
#         rep = "My name is {self.name} and my price is {self.price}"
#         return rep   
# p1=Person("my_nigga",2)
# print(repr(p1)) / print(p1)#### both are the same thing as str/repr 


# ### abstract class    , forcefully implement the method in child class or error 
# from abc import ABC,abstractmethod
# class A(ABC):
#     @abstractmethod
#     def display(self):
#         pass


###     LECTURE 1
# ###1 how to organize data 
# ### should be efficntly , e.g. linear and binary search 
# ###  efficency depends --> 1: space ,2: time complexity ,        
# ###  algorithm efficency -->  things cant be controlled 
# #                           1) hardware 
# #                           2)operating system 
# #                           3)programming language (assembly is most )
# #                           4)size of input 
# ###                         5) nature of input (sorted ,unsorted index position)
# ###  design of algorithm -->  efficency depends --> 
# #                                                1: "space" amount of memmory required as function of input size
# #                                                2: "time complexity" running time as function of input size

# ## time complexity 
# def sum(lst):
#     s=0
#     for i in range(len(lst)):
#         s=s+lst[i]
#     return s
# sum([1,2,3,4,5])    
# # line 12,128,131,132 called once
# # line 129,130 a,b,c  called n times 
# # 4N+4 (n is the iterative input size)

###                    A
# Analysis of code complexity 
## define variables, compare call , return (call time is once ) big(o)=1
### f(n)=c*g(n)   constant * function 

## while ma while aya gi to each step will  multiply by n
## nested loop becomes n**2 and moe on

### LECTURE 2
## num of iterations speed of each iteration slow to fsdt
#1 binary logn
#2 linear n 
#3 quadratic n**2
#4 exponential 2**n     most dominating
# big O starts with the most dominating term and ignore the constant



### LECTURE 3
### addition\comparison time complexity
#if i != j and array[i] + array[j] == 10: pass
# big(O) = 1 (comparison)  (addition) all of them have big(o) = 1   

### Binary search algorithm 
# need sorted array
## best case O(1)  worst case O(log n)  average case O(log n)



###1) loop (time complexity) 
## independent loop  
n=1
for i in range(n):
    for j in range(n):
        print(i, j)
# ##  O(n**2)  (n*n)
### time complexity is O(n**2)  (n*n)  independent  nested loop

for i in range(n):
    print(i)
for j in range(n):
    print(j)
# ## independent loop    bigO= n+n=2n


##2) DEPENDENT NESTED LOOP ARETHEMITIC TIME COMPLEXITY
for i in range(n):
    for j in range(i):
        print(i, j)
## dependent loop O(n**2)
## arethemitic time complexity== big(o(n**2))



### 3) geometric progression (log2 n) 2,4,8,16,32,64  independent loop  

# 1,2,3,4,5,6 
# 2,4,8,16,32,64
i = 1
while i < n:
    i = i * 2
    n = n // 2
## Geometric Progression (B(O(log n)))
## 2**n   n*log(n)    inner loop log(n) and outer loop n



### LECTURE 4
### SPACE COMPLEXITY
##  fixed part:  like  variables,
### time and space complexity trade off
## if its on ram:(trade off)  if comparision memory os taken but space is saved
## case of Amortization  : uses in array, list 
###  optimization is for worst case
## insertion sort, buble sort ,selection  : big(o(n**2))

def fact(n):
    if n==0:
        return 1
    else :
        return n*fact(n-1)
print(fact(0))    
## direct and indirect recursion  , composition/aggregation , a call b vice versa 
## comparison btw recursion and iterative
### recursion : 1 goes into stacks, if no base case> stack overflow
## big(o(n+1))   (back tracking not included)
## total num of frame in a stack>>> time complexity
## at max frames are occupied in space complexity>>> some are generated/destroyed


## for recursive sol 



### Lecture 5
## recursion practice 
def r(n):
    if str=="":
        return 0
    else:
        return n[1:]+1
    
# def max(lst,high,low):
#    if low==high:
#      return lst[low]
#    else

def rev(s):
    if s=="":
        return ""
    else:
        return s[-1]+rev(s[:-1])
# print(rev("abc"))

def fab(num):   ### time complexity
    if num<=0:
        return 0
    elif num==1 :
        return 1
    else : return fab(num-2)+fab(num-1)
# print(fab(330)) ## max num of stacks is the big(O(n)) so 330 is n 

# def binary_search(data,target,low,high):
#     if low>high:
#         return False
#     else :
#        mid=(low+high)//2
#     if data[mid]==target:
#             return True
    
#         return binary_search(data,target,low,high)


## Lecture 6   to be studied
##  USES OF RECURSION
### 1   
### 2   file system (file into files and folders)
### 3

## more space in recursion less time , due to stacks 
## more time in iteration less space

## tower of hanoi, english ruler >>>>>>>>see these codes in recursion practice

## bubble sort , selection sort , insertion sort  big(o(n**2)) time complexity  




## DFS BFS
