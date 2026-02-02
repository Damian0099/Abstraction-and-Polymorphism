from abc import ABC,abstractmethod
class Animal(ABC):
    def behave(self):
        pass
class human(Animal):
    def behave(self):
        print("I can think and understand")
class snake(Animal):
    def behave(self):
        print("I can slither and bite")
class Dog(Animal):
    def behave(self):
        print("I can jump and bark")
class lion(Animal):
    def behave(self):
        print("I can roar and attack")

o1=human()
o1.behave()
o1=snake()
o1.behave()
o1=Dog()
o1.behave()
o1=lion()
o1.behave()