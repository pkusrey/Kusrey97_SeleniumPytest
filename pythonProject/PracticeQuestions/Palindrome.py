input = "madam"
reversed_str = ""

for char in input:
    reversed_str = char + reversed_str
print(reversed_str)

if reversed_str == input:
    print("String is panlindrome")

else:
    print("string is not palindrome")