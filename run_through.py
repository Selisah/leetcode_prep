""""
Write a function that reverses a string. The input string is given as an array of characters s.

You must do this by modifying the input array in-place with O(1) extra memory.

 

Example 1:

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
Example 2:

Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
"""

"""
def function
set pointers
while loop
swap chars
return list
"""

def reverse_string(string):
    left = 0
    right = len(string) - 1
    
    while left < right:
        string[left], string[right] = string[right], string[left]
        
        left += 1
        right -= 1
        
    return string

# NEXT
"""
Given a string s, reverse only all the vowels in the string and return it.

The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.

 

Example 1:

Input: s = "IceCreAm"

Output: "AceCreIm"

Explanation:

The vowels in s are ['I', 'e', 'e', 'A']. On reversing the vowels, s becomes "AceCreIm".

Example 2:

Input: s = "leetcode"

Output: "leotcede"
"""

"""
define function
vowels
typecast
set pointers
while 
if : left pointer not vowel: move inwards
elif : right pointer not vowel: move inwards
else: both are vowels: swap and move inwards

return join list to make string
"""

def reverse_vowels(word):
    vowels = ['a', 'e', 'i', 'o', 'u']
    #return "a" in vowels
    vowels = set(vowels)
    word = list(word)
    left = 0
    right = len(word) - 1
    
    while left < right:
        if word[left].lower() not in vowels:
            left += 1
        elif word[right].lower() not in vowels:
            right -= 1
        else:
            word[left], word[right] = word[right], word[left]
            left += 1
            right -= 1
    return "".join(word)

"""
Given an input string s, reverse the order of the words.

A word is defined as a sequence of non-space characters. The words in s will be separated by at least one space.

Return a string of the words in reverse order concatenated by a single space.

Note that s may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.

 

Example 1:

Input: s = "the sky is blue"
Output: "blue is sky the"
Example 2:

Input: s = "  hello world  "
Output: "world hello"
Explanation: Your reversed string should not contain leading or trailing spaces.
Example 3:

Input: s = "a good   example"
Output: "example good a"
Explanation: You need to reduce multiple spaces between two words to a single space in the reversed string.
"""
"""
define function
split string
set pointers
while
swap elements
join 
"""

def reverse_words(words):
    words = words.split()
    left = 0
    right = len(words) - 1
    
    while left < right:
        words[right], words[left] = words[left], words[right]
        left += 1
        right -= 1
        
    return " ".join(words)


