from Oopsdemo.parent import Parent


class Child(Parent):
    num2 = 400

    def __init__(self):
        super().__init__(10,12)

    def getcompletedata(self):
        return self.a + self.b

obj = Child()
print(obj.num2)
print(obj.num)
print(obj.sumation())
print(obj.getcompletedata())



