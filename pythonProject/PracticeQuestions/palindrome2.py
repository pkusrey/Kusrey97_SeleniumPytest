input = "madam"
rev = ""

for i in input:
    rev = i + rev

if rev == input:
    print("Given input is palindrome")
else:
    print("Given input is not palindrome")

