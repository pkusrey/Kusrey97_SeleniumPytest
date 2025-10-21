data = [{"name" : "piyush","age" : 28},
        {"name" : "shreya","age" : 30}]

mydict = {
    "name" : "ankit",
    "age" : 28
}


print(data[1]["name"])
print(data[1]["age"])


# def add(x,y):
#     return x+y
#
# print(add(2,3))

add = lambda x,y:x+y
print(add(2,3))