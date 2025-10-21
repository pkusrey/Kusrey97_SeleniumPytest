num = [1,2,3,5,6]
n = max(num)
expected_sum = n*(n+1)//2
actual_sum = sum(num)
missing_num = expected_sum-actual_sum
print(missing_num)