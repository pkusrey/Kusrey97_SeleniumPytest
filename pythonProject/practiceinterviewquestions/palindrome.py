# myinput = "madam"
# rev= ""
# for  ch in myinput:
#     rev = ch+rev
#
# if rev == myinput:
#     print("its palindrome")
#
# else:
#     print("its palindrome")

def palindrome(s):
    left = 0
    right = len(s)-1
    while left<right:
        if s[left]!=s[right]:
            return False , "Given input is not a palindrome"
        left+=1
        right-=1

    return True, "Given input is a palindrome!!"

print(palindrome("madam"))

