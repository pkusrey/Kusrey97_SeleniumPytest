mydict = {"QA":["Piyush","Prathamesh"] , "Dev":{"frontend":"Kanchan" , "backend":"raj"}, "Devops":"kunal"}
print(type(mydict))
print(mydict["QA"][1])
print(mydict.get("Dev").get("backend"))

print(mydict["Dev"]["frontend"])
mydict["HR"] = "shreya"
print(mydict)
print(len(mydict))
print(mydict.keys())
print(mydict.values())
print(mydict.items())

del mydict["QA"]
print(mydict)


emp = dict(qa="Piyush",dev="kan")
print(emp)
