str = "i manifest 11lpa job in 2025 year"
longest_word = " "
max_length =0
words = str.split()


for word in words:
    if len(word) > max_length:
        max_length = len(word)
        longest_word = word

print(longest_word)

