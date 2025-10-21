class GrandParent:
    def basemethod1(self):
        print("i am grandparent method!!")

    def hello_world(self):
        print("hello world from gp")

class Parent(GrandParent):
    def basemethod2(self):
        print("i am parent method!!")

    def hello_world(self):
        print("hello world from p")

class Child(Parent):
    def childmethod(self):
        print("i am child method")

c = Child()
c.childmethod()
c.basemethod1()
c.basemethod2()
c.hello_world()
