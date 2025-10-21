class Login:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        print("hello  "+self.fname+" "+self.lname)


    def sum(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        # print(num1+num2)

        return num1+num2


p = Login("piyush", "kusrey")
total = p.sum(12,24)
print(total)

