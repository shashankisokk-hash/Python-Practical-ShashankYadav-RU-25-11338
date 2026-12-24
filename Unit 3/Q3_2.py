# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id,self.name,self.department,self.base_salary=emp_id,name,department,base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self): print(self.emp_id,self.name,self.department,type(self).__name__,f'{self.calculate_salary():.2f}')
class FullTimeEmployee(Employee):
    def calculate_salary(self): return self.base_salary*1.3+2000
class PartTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,rate,hours):
        super().__init__(emp_id,name,department,rate); self.hours=hours
    def calculate_salary(self): return self.base_salary*self.hours
class Intern(Employee):
    def __init__(self,emp_id,name,department,stipend,attendance):
        super().__init__(emp_id,name,department,stipend); self.attendance=attendance
    def calculate_salary(self): return self.base_salary*self.attendance
employees=[FullTimeEmployee(1,'Aman','IT',30000),PartTimeEmployee(2,'Riya','Admin',300,60),Intern(3,'Neha','IT',10000,.9)]
print('Monthly payroll')
for e in employees: e.display_info()
print('Total expenditure:',sum(e.calculate_salary() for e in employees))
