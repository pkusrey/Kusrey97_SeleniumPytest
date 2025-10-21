input_list = [1,2,[3,4],[5,6]]
newlist = []

def flattenlist(input_list):
    for i in input_list:
        if (type(i) is list):
            newlist.extend(newlist[i])
        else:
            newlist.append(i)

    print(newlist)

print(flattenlist(input_list))
