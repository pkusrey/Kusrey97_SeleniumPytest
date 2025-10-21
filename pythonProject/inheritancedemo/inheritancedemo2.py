class Animal:
    def __init__(self , name):
        self.name = name

    def speak(self):
        return f"animal {self.name} speaks"

class Dog(Animal):
    def sound(self):
        return f" {self.name} braks"

d = Dog("Puppy")
print(d.sound())