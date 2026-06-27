class Moth:
    def __init__(self, initialPosition):
        self.position = initialPosition

    def moveToLight(self, lightPosition):
        self.position = (self.position + lightPosition)/2  ### half its position and light position

    def getPosition(self):  ### display position
        return  self.position
# m=Moth(0)
# print(m.getPosition()) 
# m.moveToLight(10)
# print(m.getPosition( ))
# m.moveToLight(6)
# print(m.getPosition())

class Vehicle :
    def __init__(self,name,type,capacity):
        self.name = name
        self.type = type
        self.capacity = capacity
    def display(self):
        print(f"Name: {self.name}\nType: {self.type}\nCapacity: {self.capacity}")
v=Vehicle("Car","Sedan",5)
v.display()
###        weak relation so we can use composition instead of inheritance
###        if can be a part of seprate entity but dependent on another entity then we can use composition
class Owner :
    def __init__(self,name,list,id):
        self.name = name
        self.list = []
        self.id = id
    def add_vehicle(self, vehicle):
        self.list.append(vehicle)
    def DisplayInfo(self):
        print(f"Name: {self.name}\nID: {self.id}\nVehicles:")
        print(f" List of vehicles: {self.list}")
# driver=Owner("Obaid",[],123)
# driver.add_vehicle("tesla")        
# driver.DisplayInfo()

class Employee :
    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = float(salary)
    def display(self):
        print(f"Name: {self.name}\n ID e: {self.id}\n Salary: {self.salary}")

class Manager(Employee):
    def __init__(self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department

    def get_info(self):
        return f"{self.name} (ID {self.id}) is a manager of the {self.department} department and earns ${self.salary} per year"
    
class Engineer(Employee):
    def __init__(self, name, emp_id, salary, level):
        super().__init__(name, emp_id, salary)
        self.level = level

    def get_info(self):
        return f"{self.name} (ID: {self.id}) is a {self.level} engineer and earns ${self.salary} per year"
def main():
    e = Employee("Ali", 10, 50000)
    m = Manager("Bob", 20, 80000, "IT")
    eng = Engineer("Mango", 30, 70000, "premium")
    print(e.display())
    print(m.get_info())
    print(eng.get_info())

main()    


###           Abstraction
#  when a and b are seprate entity but a create b both have thier own memory elemnts

class B(object):pass

class A(object):
    def __init__(self,b):
        self.b=B
b=B()       
a=A(b)