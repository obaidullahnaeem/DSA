# class RentalItem:
#     def __init__(self, item_id, name):
#         self.item_id = item_id
#         self.name = name
#         self.is_rented = True ### if avaliable then true

#     def rent_item(self):
#         if self.is_rented:  ## true mean avaliable 
#             self.is_rented = False
#             return True
#         else: return False

#     def return_item(self):
#         if not self.is_rented: ## false mean not avaliable
#             self.is_rented = True 
#             return True
#         else: return False

#     def __str__(self):
#         status = "Rented" if not self.is_rented else "Available" ## flase rented , true avaliable 
#         return f"Item ID: {self.item_id}, Name: {self.name}, Status: {status}"
# car1= RentalItem("001", "bob")
# car1.rent_item()
# car1.return_item()
# print(car1)
# class Camera(RentalItem) :
#     def __init__(self, item_id, name, brand, resolution):
#         super().__init__(item_id, name)  # Call parent constructor with item_id and name
#         self.brand = brand
#         self.resolution= resolution
#     def __str__(self):
#         return f"Camera Brand: {self.brand}, Resolution: {self.resolution}"
# cam1= Camera("bao", "69K","canon","4k")
# print(cam1 )



class Course :
    def __init__(self, course_id,title, instructor,enrolled_students):
        self.course_id = course_id
        self.title = title
        self.instructor = instructor
        self.enrolled_students = []
    def add_students(self, student):
        if student not in self.enrolled_students:
            self.enrolled_students.append(student)
            return "Student added successfully."
        return "Student is already enrolled you dumb ."
    def remove_student(self,student):
        if student in self.enrolled_students:
            self.enrolled_students.remove(student)
            return "Student dropped successfully."
        return "Student not enrolled you dumb" 
    def list_students(self):
        return self.enrolled_students
    def __str__(self):
        return f"Class ID: {self.course_id}, Title: {self.title}, Instructor: {self.instructor}, Enrolled Students: {len(self.enrolled_students)}"
class Assignment:
    def __init__(self, assignment_id, course, title, due_date):   
        self.assignment_id = assignment_id
        self.course = course
        self.title = title
        self.due_date = due_date
    def show_details(self):
        return f"Assignment ID: {self.assignment_id}, Course: {self.course}, Title: {self.title}, Due Date: {self.due_date}"   
aas= Assignment("one", "math", "algebra", "tomorrow")
print(aas.show_details())  

class Platform:
    def __init__(self):
        self.students = []
        self.courses = []
        self.assignments = []
    def register_student(self,student):
        if student not in self.students:
            self.students.append(student)
            return "Student registered successfully."
        return "Student is already registered."
    def add_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            return "Course added successfully."
        return "Course already exists."
    def list_courses(self):
        return self.courses   
    def list_assignment(self):
        return self.assignments
xo= Platform()
xo.register_student("Obaidullah Naeem")
xo.add_course("Data Structure ")
xo.add_course(" Algorithm")
print(xo.list_courses())
# print()