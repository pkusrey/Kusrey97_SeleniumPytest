class A:
    def sum(self):
        print("sum is 15")

class B(A):
    def sum(self):
        print("sum is 25")
    def ttoal(self):
        return True

obj1 = A()
obj1.sum()

obj2 = B()
obj2.sum()