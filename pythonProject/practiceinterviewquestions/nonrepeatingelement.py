def longest_substring(s):
    seen = []
    j = 0
    max_len = 0

    for i in range(len(s)):
        while s[i] in seen:
            seen.remove(s[j])
            j += 1
        seen.append(s[i])
        if len(seen)>max_len:
            max_len=len(seen)
    seen_str = "".join(seen)

    return max_len,seen_str

print(longest_substring("aaabbcccdef"))

s = "aaabbcccdef"