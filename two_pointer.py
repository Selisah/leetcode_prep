"""
Valid Palindrome
Given a string, return True if the string is a pallindrome, false if not.
"""

"""
input = "aHannah"
output = True

Hannah
racecar
madam

define function
reverse string
compare
return 
"""


def is_word_palindrome(word):
    # word = word.lower()
    # reversed_word = word[::-1]
    # return list(word) == reversed_word

    l, r = 0, len(word) - 1
    while l <= r:
        if word[l] != word[r]:
            return False

        l += 1
        r -= 1

    return True
