import json

config_path = "C:\\Users\\pkusr\\PycharmProjects\\pythonProject\\openfile\\textfile.txt"
config_pathjson = "C:\\Users\\pkusr\\PycharmProjects\\pythonProject\\openfile\\textfile.json"

with open(config_path,'r') as f:
    data = f.read()

print(data)

try:

    with open(config_pathjson , 'r') as j:
        datakey = json.load(j)

    print(datakey["firstname"])
except Exception as e:
    print(e)

finally:
    print("closing the program")


# with open(config_path,'w') as f:
#     data = f.write("i will get this job")
#
# print(data)


