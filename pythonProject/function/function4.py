def check_even_num(list):
    even_num = []

    for x in list:
        if x%2==0:
            even_num.append(x)

        else:
            pass
    return even_num


result = check_even_num([10,20,23,43,67])
if len(result)>0:
   print(result)

