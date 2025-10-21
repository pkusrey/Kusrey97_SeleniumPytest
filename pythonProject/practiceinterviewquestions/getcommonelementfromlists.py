arr1 = [1,2,3,4]
arr2 = [2,3,4]
common = []

for i in arr1:
    if i in arr2 and i not in common:
        common.append(i)

print(common)
