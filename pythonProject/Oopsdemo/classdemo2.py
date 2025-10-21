class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def show(self):
        print(f"{self.make} and {self.model}")

honda = Car("Honda", "City")
honda.show()

# inheritance
class VW(Car):
    def __init__(self, color, age, make, model):
        super().__init__(make , model)
        self.color = color
        self.age = age

    def show(self):
        print(f"{self.make},{self.model}, {self.color}, {self.age}")

vw1 = VW("blue", 2, "Honda", "City")
vw1.show()



# encapsulation
class Bank:
    def __init__(self, account):
        self.__account = account
#         above is __ is private

    def get_account(self):
        return  self.__account

bank = Bank(12345)
print(bank.get_account())


