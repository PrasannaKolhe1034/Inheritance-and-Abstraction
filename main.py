class Person(object):
    def __init__(self, name, idnumber):
     self.name= name
     self.idnumber= idnumber

     def display(self):
        print(self.name)
        print(self.idnumber)

class Employee:
   def __init__(self, name, idnumber, salary, post):
      self.salary= salary
      self.post= post
      Person.__init__(self, name, idnumber)
a=Employee('Penguin', 20210401, 1500, 'intern')
      
       

