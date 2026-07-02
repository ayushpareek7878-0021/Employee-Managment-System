class Employe:
    # yha pr constructor use kiya h ke object create hote he sab automatically chala
    def __init__(self,name,age,position,salary,department,location):
        self.__name = name # yha pr double underscose es liya use kiya h take ya private rhe
        self.__age = age
        self.__position = position
        self.__salary = salary
        self.department = department # or yha pr double underscose use nhi kiya kyu ke ya public chaiya.
        self.location = location
# es ko getter method bol ta h use kr ta h private ko bhr access kr na k leya 
    def get_name(self):
     return self.__name  
    def get_age(self):
     return self.__age
    def get_position(self):
     return self.__position  
    def get_salary(self):
     return self.__salary  
    
    # yha per setter method use kra h setter value ko update kr ta h jb value private rate h tb
    # setter methood ma sab lik na h jo jo update r na h 
    def set_name(self, new_name):
     self.__name = new_name
    def set_age(self, new_age):
     self.__age = new_age
    def set_position(self, new_position):
     self.__position = new_position
    def set_salary(self, new_salary):
     self.__salary = new_salary
    def set_department(self,new_department):
      self.department = new_department
    def set_location(self,new_location):
      self.location = new_location  

# ya es liya lika h kyu ke agr employe ke detail ko ek sath print kr na ho to es ko use kr ta h 

    def display(self):
      print("name:",self.get_name()) # yha per get_name es liya use kiya kyu ke ya private h or private ko acces kr na k liya get use kiya h 
      print("age:",self.get_age())
      print("position:",self.get_position())
      print("salary:",self.get_salary())
      print("department",self.department)
      print("location",self.location)


class Employee_manager: # yha bnaye h employe ko manage kr na k leya 
  def __init__(self): # ab es k nicha pass lika aata h pr vo apn agr hta dega to us nicha function ka logic lik na hoga tb he pass ko hta skta h other wise nhi hta skta agr logic nhi lik na to pass lik na he hoga nhi to es k nicha koi dusra function nhi bna payga.
    self.employees = []   # yha employe ke empty list h ya es liya bnaye h take employe k data yha pr save ho ska
    self.load_employe()
# yha bnaya h new function data ko load kr na k liya agra ya nhi bnate to ya dikat aa rhe te ke data deya es ko or data save hogya .txt file ma pr jb program dubara ru kro ga or new data doge vo data be us file ma he save hoga pr jb data ko view kra ga to kaval dikaye ga new data jo es time pr lika h pura na vala nhi dikaye ga kyu ke phale data read ho rha employe ke list ma sa pr ab ya function bna deya to data read ho ga .txt ma sa to pura data be print kr payga
  def load_employe(self): # function bnya h s
    
    try: # ya exception handleing k liya
      with open("employee.txt","r") as file:  # yha pr file ko open kr rhe h read mode ma. "r"= ka matlab read
        for line in file: # ab file ko line by line pd rhe h 
          data = line.strip().split(",") #strip extra space de rha h. # split comma ka use kr string ko tukdo ma tod deta h jes ke vja sa ab alag ho jate h name,age,position etc 
          emp = Employe(    # yha pr ek nya object bna rhe h
            data[0].strip(), # strip extra space da rhe h or ya jo lika h data ya sab object k he h name,age,etc es bs asa lik diya 
            int(data[1]),
            data[2].strip(),
            float(data[3]),
            data[4].strip(),
            data[5].strip()
          )

          self.employees.append(emp)  #ab .txt file ko list ma append kr rhe h

    except FileNotFoundError: # ya es liya lika h agr uper .txt file na mila to error na aaye or code aage chel jaye
      pass      

   

  # ya h file handling es sa ab data save rhe ga 
  def save_employe(self,emp):
    with open("employee.txt","a") as file: # a ka mean new data save kra ga purana delete nhi kra ga
      # ya h query 
      file.write( 
        f"{emp.get_name()}, {emp.get_age()}, {emp.get_position()}, {emp.get_salary()}, {emp.department}, {emp.location}\n"
      )


  def rewrite_file(self): # ya es liya lik rhe h take update k baad be change hota rhe agr ya nhi lika ga to update k baad m file kuch change nhi hoga ap ya use kiya h to update ma jo change kiya h vo hojaye ga
            with open("employee.txt", "w") as file:
                for emp in self.employees:
                    file.write(
                        f"{emp.get_name()}, {emp.get_age()}, {emp.get_position()}, {emp.get_salary()}, {emp.department}, {emp.location}\n"
                        )


#ya bna ya employe ko add kr na k leya input sa 

  def create_employee(self): # ab ya function bnaya h or ek claas k andr bhaut sare function bna skta h.

    while True: # ya es liya lga ya take jitna chaiye utna employe add kr ska.
     em = input("enter employe name: ")
     ag = int(input("enter age of employe: "))
     pos = input("enter position of employe: ")
     sal = float(input("enter a salary: "))
     dep = input("enter a dpartment of employe: ")
     loc = input("enter a location of employe: ")

     employe_object = Employe(em,ag,pos,sal,dep,loc) # ya object es liya bnaya h take employe k sara data ko list ma append kr sko
     self.employees.append(employe_object)
     self.save_employe(employe_object)
     print("employe added succesfully")

     choice = input("add another employe? (yes/no): ")
     if choice.lower() == "no": # lower es liya lika h take aap word ko capital letter ma do ya small ma ya kaam kr lega  
      
       break
     
      
# ya employe ko search kr na k leya bna ya h 
  def search_employe(self):
    # se_want = input("enter you want searching (yes/no): ") # ya es liya lgaya ke icha ho agr search kr na ke to he kro otherwise mt kro
    # if se_want == "no":
    #   return # return es liya h take ya agr sai ho to yha pr bnd ho jaye or break es liya nhi liya h kyu ke break ka use loop ma stop ke na ka hota vo function ya or kese chiz ko stop nhi krta.
    search_name = input("enter employee name who search: ")
    found = False
    for i in self.employees:
      if i.get_name().lower() == search_name.lower(): # get name es liya use kr ta h kyu ke name private h. or get_name() k sath bracket es liya use kiya kyu ya function h.
        i.display()
        found = True
        break
    if found == False:
      print("employee not found")  

    choice = input("enter for more search(yes/no): ")
    if choice == "no":
      return  

# ya employe ko read kr na k leya h 
  def read_employe(self):
    # re_want = input("enter you want read or not(yes/no): ")
    # if re_want == "no":
    #   return
    
    if len(self.employees) == 0:
      print("not any employe present") 
      return # return ko yha pr es liya use kiya h ke agr ya sai h to yha pr he program bnd hojaye or break use es liya nhi kiya kyu ke break loop k time pr use hota h bina loop k break use nhi hota h
    
    for i in self.employees: # ya loop lgaya h jo uper list bnaye h us ma 
      i.display() # es ka matlab h ke jo be loop ma h vo sab print ho jao 
      # or yha pr display es liya use kiya kyu ke uper display function ma sare detail to sare detail print ho jaye ge

  def update_employe(self):
    # up_want = input("enter you want update or not(yes/no): ")
    # if up_want == "no":
    #   return

    up_name = input("enter a name of employe for update data: ")

    found = False
    for i in self.employees:
      if i.get_name().lower() == up_name.lower():
        print("employe found start for update detail") 
        # ya sab setter ke vja sa possible h 
        new_name = input("enter a new name: ")
        if new_name != "":
          i.set_name(new_name)
        
        new_age = input("enter a new age: ")
        if new_age != "":
          i.set_age(int(new_age))

        new_position = input("enter a new position: ")  
        if new_position != "":
          i.set_position(new_position)

        new_salary = input("enter a new salary: ")
        if new_salary != "":
          i.set_salary(float(new_salary))

        new_department = input("enter a new department: ")
        if new_department != "":
          i.set_department(new_department)

        new_location = input("enter a new location: ")
        if new_location != "":
          i.set_location(new_location) 


        print("employee updated successful")
        found = True
        self.rewrite_file()
        print("employe update successfuly")
        break
    if found == False:
        print("employee not found") 

  def delete_employe(self) :
    # de_want = input("enter you want delete (yes/no): ")
    # if de_want == "no":
    #   return
    de_employe = input("enter name who delete: ")
    found = False
    for i in self.employees:
      if i.get_name().lower() == de_employe.lower():
        self.employees.remove(i)  
        self.rewrite_file()  
        print("employe delete succesfuly")
        found = True
        break

    if found == False:
      print("employe not found ") 
      return  



system = Employee_manager()
while True:

 print("1. create_employee")
 print("2. search_employe")
 print("3.read_employe")
 print("4. update_employe")
 print("5.delete_employe")

 choice = input("enter your choice: ")
 if choice == "1":
   system.create_employee()
 elif choice == "2":
   system.search_employe()
 elif choice == "3":
   system.read_employe()
 elif choice == "4":
   system.update_employe()    
 elif choice == "5":
   system.delete_employe()
 else:
   print("no choice is present")
# yha pr create or search ko call kr rhe h tb ya run ho rha h      
# manager = Employee_manager()
# manager.create_employee()
# manager.search_employe()
# manager.read_employe()
# manager.update_employe()
# manager.delete_employe()
  
      

