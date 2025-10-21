
try:

    content = open("C:\\Users\\pkusr\\PycharmProjects\\pythonProject\\exceptionshandling\\demo2.text" , "r")
    print(content.read())
    print("have a nice day")

except FileNotFoundError as e:
    print(e)
    print("No File error found")

print("last statement")