class Person:
    def __init__(self, fname, lname):
      self.firstname=fname
      self.lastname=lname

    def printname(self):
       print(self.fname, self.lname) 

class Student(Person):
   def __init__(self, fname, lname, year):
      super().__init__(fname, lname) 
      self.graduationyear= year    

x=("Prasanna", "Kolhe", 2013)
x.printname()
print(x.graduationyear)        