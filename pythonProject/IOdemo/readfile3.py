import os
current_dir = os.getcwd()
filepath = os.path.dirname(current_dir)
print(filepath)
# filepath = os.path.join(current_dir ,"")



with open(filepath+"\\whileloop\\textfile2.txt") as f:
    data = f.read()
    print(data)



