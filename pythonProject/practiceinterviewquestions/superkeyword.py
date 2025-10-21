class Parent:
    def __init__(self):
        print("parent constructor")

    def greet(self):
        return "good morning"


class Child(Parent):
    def __init__(self,title):
        super().__init__()
        self.title = title
        print("child constructor")
    def greet(self):
        return super().greet() +" enter your name"+self.title


c = Child()
print(c.greet())




