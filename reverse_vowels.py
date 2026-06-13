def reverse_vowels(s):
    s = list(s)
    vowels = {"a", "e", "i", "o", "u"}
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left].lower() not in vowels:
            left += 1
        elif s[right].lower() not in vowels:
            right -= 1
        else:
            s[left], s[right] = s[right], s[left]

            left += 1
            right -= 1

    return "".join(s)


s = "IceCreAm"
print(reverse_vowels(s))
