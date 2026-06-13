"""
You are given an integer array num. For each index i, check:
• Whether num[i] appears earlier in the array
• Whether num[i] appears later in the array
Using these results, build two binary strings of length n:
• String 1: '1' if num[i] appears earlier, otherwise '0'
• String 2: '1' if num[i] appears later, otherwise '0'
Return both strings as:
• [string1, string2].
Example 1
Suppose num = [1, 2, 3, 2, 1].
Output: ["00011", "11000"]
Bit Value Calculations Summary:
• For i = 0, the value 1 does not occur earlier in the array, but it does occur later. The two strings are now ["0", "1"].
• For i = 1, the value 2 does not occur earlier in the array, but it does occur later. The two strings are now ["00", "11"].
• For i = 2, the value 3 does not occur earlier or later in the array. The two strings are now ["000", "110"].
(Similar analyses are performed on the remaining values to reach the final output).
Example 2
num = [1, 3, 2, 3, 4, 1]
Output: ["000101", "110000"]
Constraints
• 1 <= n <= 10000
• 0 <= num[i] <= 10000
Test Case Input Format
The first line contains the integer n.
The next n lines contain an integer element of num[].
"""

"""
Example 1
Suppose num = [1, 2, 3, 2, 1, 4].
Output: earlier = "000111"
        later   = "110100"
"""

"""
e = ""
l = ""

seen = dict()
loop through num:
    i not in seen:
        dict(i) = 1

123214
before
{1 : 0
 2 : 1
 3 : 2
 4 : 5}
after
{1: 4
 2: 3
 3: 2
 4: 5}

0 < 4
1 < 3
2 = 2

4 > 0

0 4 appears behind
1 3 appears behind
2 2 same
3 1 appears before
4 0 appears before
5 5 same

# 123214
0 4
1 3
2 

result = ["000110", 110]


123214
seen = dict()
e = ''
for i in range(len(nums)):
    if nums[i] not in seen:
        e += "0"
    else:
        e += "1"
    seen(nums[i]) = i 

seen = {
1: 4
2: 3
3: 2
4: 5
}

for i in range(len(nums)):
    if seen[nums[i]] > i:
        l += 1
    else:
        l += 0

return [e, l]
"""
