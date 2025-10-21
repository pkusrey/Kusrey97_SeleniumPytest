class Calculator:
    num = 100
    def __init__(self,a,b):
        print("default constructor")
        self.a =a
        self.b =b
    def getdata(self):
        print("i am executing as method")

    def sumation(self):
        return self.a + self.b

c = Calculator(2,3)
c.getdata()
print(c.num)

print(c.sumation())
c1 = Calculator(4,5)
print(c1.sumation())
