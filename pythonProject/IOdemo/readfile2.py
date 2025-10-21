with open("textfile.txt") as f:
    print("current status:- ", f.closed)
    data = f.read()
    print(data)
    
print("state of the file", f.closed)