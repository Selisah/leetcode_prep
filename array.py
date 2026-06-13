"""
Search in a Sorted Array

Given a sorted array of integers nums (in ascending order) and an integer target, return the index of target if it exists in the array. Otherwise, return -1.

Example 1

nums = [-1,0,3,5,9,12]
target = 9

Output: 4

Example 2

nums = [-1,0,3,5,9,12]
target = 2

Output: -1
Core Intuition
"""


def search(nums, target):

    for index, num in enumerate(nums):
        if num == target:
            return index

    return -1


nums = [-1, 0, 3, 5, 9, 12]
print(search(nums, 9))
