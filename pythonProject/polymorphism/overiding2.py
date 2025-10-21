class Parent:
    def son(self):
        return "i am son of parent class"

class Child(Parent):
    def son(self):
        return "i am son of child class"


c = Child()
print(c.son())