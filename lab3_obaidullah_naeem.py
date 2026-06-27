# ### task 1

# class Patient:
#     def __init__(self, patient_id, name, age, disease, status="Admitted"):
#         self.__patient_id = patient_id    
#         self.__name = name
#         self.__age = age
#         self.__disease = disease
#         self.__status = status

    
#     def admit_patient(self):
#         self.__status = "Admitted"
        
#     def discharge_patient(self):
#         self.__status = "Discharged"
        
#     def display(self):
#         return f"Patient ID: {self.__patient_id}\n Name: {self.__name}\n Age: {self.__age}\n Disease: {self.__disease}\n Status: {self.__status}" 
    
#     def to_file_string(self):  ### store info in txt file
#         return f"{self.__patient_id},{self.__name},{self.__age},{self.__disease},{self.__status}\n"
    
#     @staticmethod
#     def from_file_string(line): ##reding info from file 
# ### line--> 1 patient_id 2name 3 age 4 disease 5 status="Admitted")
#         parts = line.strip().split(",")  
#         return Patient(parts[0], parts[1], parts[2], parts[3], parts[4])
    
# class Clinic:
#     def __init__(self):
#         self.filename = "patients.txt"

#     def add_patient(self, patient):
#         with open(self.filename, "w") as file:
#             file.write(patient.to_file_string())

#     def view_patients(self):   ## for all patients in file
#         try:
#             with open(self.filename, "r") as file:
#                 for line in file:
#                     patient = Patient.from_file_string(line) ##class called directly (static method)
#                     print(patient.display())      
#         except FileNotFoundError:
#             print("No patients found.")
    
#     def search_patient(self, patient_id):
#         try:
#             with open(self.filename, "r") as file:
#                 for line in file:
#                     patient = Patient.from_file_string(line)
#                     if patient._Patient__patient_id == patient_id:
#                         print(patient.display())
#                         return
#             print("Patient not found.")
#         except FileNotFoundError:
#             print("No patients found.")        
#     def discharge_patient(self, patient_id):
       
#         with open(self.filename, "r") as file:
#             lines = file.readlines()
#         with open(self.filename, "w") as file:
#             for line in lines:
#                 patient = Patient.from_file_string(line)
# ####"{self.__patient_id},{self.__name},{self.__age},{self.__disease},{self.__status}\n"                   
#                 if patient._Patient__patient_id == patient_id:
#                     patient.discharge_patient()  ## status changes
#                 else:
#                     print("No patients found.")        
#     def update_status(self, patient_id):
#         with open(self.filename, "r") as file:
#             lines = file.readlines()
#         with open(self.filename, "w") as file:
#             for line in lines:
#                 patient = Patient.from_file_string(line)
#                 if patient._Patient__patient_id == patient_id:
#                     if patient._Patient__status=="Admitted ":  ## status changes
#                         patient._Patient__status="Discharged"
#                     else:
#                         patient._Patient__status="Admitted"    
#                 file.write(patient.to_file_string())
#     def save_all_patients(self, save=[]):
#         with open(self.filename, "r") as file:
#             lines=file.readlines()
#             for patient in lines:
#                 save.append(Patient.from_file_string(patient))
#         return save
# clinic = Clinic()
# while True:
#     print("Patient Record Management System")
#     num=input(" 1: Add new Patient  \n" 
#               " 2: View all patients: \n" 
#               " 3: Search Patient by ID \n"
#               " 4: Discharge Patient \n"
#                " 5: Update Status \n"
#                " 6: Exit \n")
    
#     if num == "1":
#         patient_id = int(input("Enter patient ID to add: "))
#         name = input("Enter patient name: ")
#         age = int(input("Enter patient age: "))
#         disease = input("Enter patient disease: ")
#         p = Patient(patient_id, name, age, disease)
#         clinic.add_patient(p)
#     elif num == "2":
#         clinic.view_patients()
#     elif num == "3":
#         patient_id = int(input("Enter patient ID to search: "))
#         clinic.search_patient(patient_id)
#     elif num == "4":
#         patient_id = int(input("Enter patient ID to discharge: "))
#         clinic.discharge_patient(patient_id)
#     elif num == "5":
#         patient_id = int(input("Enter patient ID to update status: "))
#         clinic.update_status(patient_id)
#     elif num == "6":
#         break

# # p1 = Patient("101", "Ali", 22, "Flu")
# # p2 = Patient("102", "Ahmed", 30, "Fever")
# # clinic = Clinic()
# # clinic.add_patient(p1)
# # clinic.add_patient(p2)
# # clinic.view_patients()
# # clinic.search_patient("101")
# # clinic.discharge_patient("101")
# # clinic.view_patients()


class Patient:
    def __init__(self, patient_id, name, age, disease, status="Admitted"):
        self.__patient_id = patient_id    
        self.__name = name
        self.__age = age
        self.__disease = disease
        self.__status = status

    def admit_patient(self):
        self.__status = "Admitted"
        
    def discharge_patient(self):
        self.__status = "Discharged"
        
    def display(self):
        return f"Patient ID: {self.__patient_id}\n Name: {self.__name}\n Age: {self.__age}\n Disease: {self.__disease}\n Status: {self.__status}" 
    
    def to_file_string(self):
        return f"{self.__patient_id},{self.__name},{self.__age},{self.__disease},{self.__status}\n"
    
    @staticmethod
    def from_file_string(line):
        parts = line.strip().split(",")  
        return Patient(parts[0], parts[1], parts[2], parts[3], parts[4])
    

class Clinic:
    def __init__(self):
        self.filename = "patients.txt"
    def add_patient(self, patient):
        with open(self.filename, "a") as file:
            file.write(patient.to_file_string())
    def view_patients(self):
        try:
            with open(self.filename, "r") as file:
                for line in file:
                    patient = Patient.from_file_string(line)
                    print(patient.display())      
        except FileNotFoundError:
            print("No patients found.")
    
    def search_patient(self, patient_id):
        try:
            with open(self.filename, "r") as file:
                for line in file:
                    patient = Patient.from_file_string(line)
                    if patient._Patient__patient_id == str(patient_id):
                        print(patient.display())
                        return
            print("Patient not found.")
        except FileNotFoundError:
            print("No patients found.")        

    def discharge_patient(self, patient_id):
        with open(self.filename, "r") as file:
            lines = file.readlines()

        with open(self.filename, "w") as file:
            found = False
            for line in lines:
                patient = Patient.from_file_string(line)
                if patient._Patient__patient_id == str(patient_id):
                    patient.discharge_patient()
                    found = True
                file.write(patient.to_file_string())

            if not found:
                print("Patient not found.")

    def update_status(self, patient_id):
        with open(self.filename, "r") as file:
            lines = file.readlines()

        with open(self.filename, "w") as file:
            for line in lines:
                patient = Patient.from_file_string(line)
                if patient._Patient__patient_id == str(patient_id):
                    if patient._Patient__status == "Admitted":
                        patient._Patient__status = "Discharged"
                    else:
                        patient._Patient__status = "Admitted"

                file.write(patient.to_file_string())
    def save_all_patients(self, save=None):
        if save is None:
            save = []
        with open(self.filename, "r") as file:
            lines = file.readlines()
            for patient in lines:
                save.append(Patient.from_file_string(patient))
        return save
clinic = Clinic()

while True:
    print("Patient Record Management System")
    num = input(" 1: Add new Patient  \n" 
                " 2: View all patients: \n" 
                " 3: Search Patient by ID \n"
                " 4: Discharge Patient \n"
                " 5: Update Status \n"
                " 6: Exit \n")
    
    if num == "1":
        patient_id = input("Enter patient ID to add: ")  
        name = input("Enter patient name: ")
        age = input("Enter patient age: ")
        disease = input("Enter patient disease: ")
        p = Patient(patient_id, name, age, disease)
        clinic.add_patient(p)
        print("Patient added successfully.","\n\n")

    elif num == "2":
        clinic.view_patients()
        print("Patient Records viewed successfully.","\n\n")

    elif num == "3":
        patient_id = input("Enter patient ID to search: ")  
        clinic.search_patient(patient_id)
        print("Patient Searched successfully.","\n\n")

    elif num == "4":
        patient_id = input("Enter patient ID to discharge: ")  
        clinic.discharge_patient(patient_id)
        print("Patient Discharged successfully.","\n\n")

    elif num == "5":
        patient_id = input("Enter patient ID to update status: ")  
        clinic.update_status(patient_id)
        print("Patient status updated successfully.","\n\n")

    elif num == "6":
        print("Exiting the system. See you soon!")
        break