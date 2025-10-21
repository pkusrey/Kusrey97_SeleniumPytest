class A:
    def __init__(self):
        print("i am from class A")


class B(A):
    def __init__(self):
        # super().__init__()
        A().__init__()
        print("i am from class B")

# obj1 = A()
obj2 = B()
