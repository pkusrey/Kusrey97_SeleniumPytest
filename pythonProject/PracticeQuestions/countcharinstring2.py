



def count_char(string):
    char_count = {}
    for char in string:
        if char in char_count:
            char_count[char] = char_count[char]+1

        else:
            char_count[char] =1

    return char_count

input = "piyush kusrey"
print(count_char(input))




