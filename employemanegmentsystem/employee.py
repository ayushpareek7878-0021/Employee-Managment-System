import os

os.makedirs("data", exist_ok=True)

class Employe:
    # yha pr constructor use kiya h ke object create hote he sab automatically chala
    def __init__(self,name,age,position,salary,department,location):
        self.__name = name
        self.__age = age
        self.__position = position
        self.__salary = salary
        self.department = department
        self.location = location
# es ko getter method bol ta h use kr ta h private ko bhr access kr na k leya 
    def get_name(self):
     return self.__name  
    def get_age(self):
     return self.__age
    def get_position(self):
     return self.__positon  
    def get_salary(self):
     return self.__salary  
    
    # yha per setter method use kra h setter value ko update kr ta h jb value private rate h tb
    def set_name(self, new_name):
     self.__name = new_name
    def set_age(self, new_age):
     self.__age = new_age
    def set_positon(self, new_position):
     self.__salary = new_position
    def set_salary(self, new_salary):
     self.__salary = new_salary


    # yha pr function bnaya agr kese be employe ka data ek baar ma print kr na h to es function ko call kr la ga tb sara data ek baar ma print ho jaye ga
    def display(self):
        print("name=",self.__name)
        print("age=",self.__age)
        print("position=",self.__position)
        print("salary=",self.__salary)
        print("department=",self.department)
        print("location=",self.location)

# yha pr employe create kr deya ke kitna employe chaiye or sab ke detail be add kr de 

e1 = Employe("ayush",20,"manager",300000,"IT","sikar")
e2 = Employe("gaurav",21,"Developer",50000,"IT","sikar")
e3 = Employe("keshav",20,"Tester",200000,"IT","sikar")
e4 = Employe("himanshu",19,"Accountant",100000,"finance","sikar")


# yha pr sab employe ka data ko print kr deya h agr koi paticualr detail print kr h like (salary)etc tb be kr skta h or tb function ko call kr na ke jarurat nhi h
e1.display()
e2.display()
e3.display()
e4.display()

# yha file handeling vala operation lgadeya. kyu ke file handeling data ko permanent save kr ta h.

# yha file ko open kiya h or data es liya lika h ke permanant save rhe 
# open kiya or write kiya h
with open("data/current_Employee.txt", "w") as file:
    file.write("ayush,20,manager,300000,IT,sikar\n")
    file.write("gaurav,21,Developer,50000,IT,sikar\n")
    file.write("keshav,20,Tester,200000,IT,sikar\n")
    file.write("himanshu,19,Accountant,100000,finance,sikar\n")

     # or yha pr file open kiya h
with open("data/current_Employee.txt", "r") as file: # file open ke or "r" ka matlab file read kr rha h 
    for line in file: # file ko line by line read kr rha h
        print(line) # or jo line mile us print kr rha h


employe_data = [e1,e2,e3,e4]
print("searching employe")  
em_name = input("enter employe name: ")
found = False
for i in employe_data:
   if i.get_name() == em_name:
      print(em_name, "is present ")
      found = True
   else:
    print("employe not present")
        


