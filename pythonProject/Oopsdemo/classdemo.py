class Person:
    name = "Piyush"


    def welcome(self):
        print("hello python")

    def hello(self):
        print("hellow world ")

    def sum(self, num1, num2):
        print(num1+num2)



# p.welcome()
# p.hello()
# Person.welcome(p)
# p.sum(12, 10)

# print(p.hello)
# print(p.welcome)
p = Person()
p.name = "Piyush"
p.country = "india"
p.number = 7389629960

q = Person()
q.name = "Shreya"
q.country = "US"
q.number = 7389629960

print(q.name)
print(p.name)

