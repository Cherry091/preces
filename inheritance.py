from abc import ABC, abstractmethod

class Pet(ABC):
    def __init__ (self, name):
        self.name = name
        
    @abstractmethod
    def speak(self):
        pass
class Dog(Pet):
    def __init__(self, name):
        pass
    
    def speak(self):
        print("Vau")
class Cat(Pet):
    def __init__(self, name):
        pass
pet1 = Dog("Reksis")
pet1.speak()
pet2 = Cat("Muris")
print(pet1.speak())