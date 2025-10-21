class Parent:
    def son(self):
        return " i am method of parent class"

    def son(self, name ,age):
        self.name = name
        self.age = age
        return age , name

p = Parent()
print(p.son("piyush" , 28))

