def reverse_words(s):
    s = s.split()
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

    return " ".join(s)


s = "this is a good day"
print(reverse_words(s))
