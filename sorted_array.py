"""
Search in a Sorted Array

Given a sorted array of integers nums (in ascending order) and an integer target, return the index of target if it exists in the array. Otherwise, return -1.

Example 1

nums = [-1,0,3,5,9,12]
        l           r
target = 9

Output: 4

Example 2

nums = [-1,0,3,5,9,12]

target = 2

Output: -1
"""


def search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif target > nums[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return -1


"""
Find First Occurrence of Target in a Sorted Array

Given a sorted array that may contain duplicates, return the index of the first occurrence of target. If the target does not exist, return -1.

Example:

nums = [1, 2, 2, 2, 3, 4]
        l     m       r
target = 2
Output: 1

"""


def occurence(nums, target):
    left = 0
    right = len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid
            right = mid - 1
        elif target > nums[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return result
