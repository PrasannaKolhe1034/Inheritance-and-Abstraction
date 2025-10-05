from abc import ABC, abstractmethod

class Animal(ABC):
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print("I can run and walk")  

class Snake(Animal):
    def move(self):
        print("I can crawl")

class Bird(Animal):
    def move(self):
        print('I can sing and fly')         

class Lion(Animal):
    def move(self):
        print('I can roar')

H=Human()
H.move()

S=Snake()
S.move()

B=Bird()
B.move()

L=Human()
L.move()

