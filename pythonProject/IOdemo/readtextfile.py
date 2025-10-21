

try:
    f = open("C:\\Users\\pkusr\\PycharmProjects\\pythonProject\\IOdemo\\textfile1.txt" , "r")
    data = f.read()
    print(data)
except FileNotFoundError as e:
    print("provide correct file path")
finally:
    f.close()


