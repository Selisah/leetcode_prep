"""
Running Sum of 1D Array

Given an integer array nums, return the running sum of nums.

The running sum of nums is defined as runningSum[i] = nums[0] + nums[1] + ... + nums[i].

Example 1:
Input: nums = [1,2,3,4]
Output: [1,3,6,10]

Example 2:
Input: nums = [1,1,1,1,1]
Output: [1,2,3,4,5]

Example 3:
Input: nums = [3,1,2,10,1]
Output: [3,4,6,16,17]

Constraints:

1 <= nums.length <= 1000

-10^4 <= nums[i] <= 10^4

"""

"""
pseudocode
function
total pointer
loop through array


"""
def running_sum(nums):
    total = 1
    for num in range(1, len(nums)):
        nums[total] = nums[num] + nums[num - 1]
        
        total += 1
        
    return nums
nums = [1, 1, 1, 1, 1 ,1]
print(running_sum(nums))


def running_sum(nums):
    total_sum = 0
    for i in range(len(nums)):
        total_sum += nums[i]
        nums[i] = total_sum

    return nums
nums = [1, 1, 1, 1, 1 ,1]
print(running_sum(nums))


"""
2. Range Sum Query - Immutable


Given an integer array nums, handle multiple queries of the following type:

sumRange(left, right): Return the sum of the elements of nums between indices left and right, inclusive.

Implement the NumArray class:

NumArray(int[] nums) Initializes the object with the integer array nums.

int sumRange(int left, int right) Returns the sum of nums[left] through nums[right] inclusive.

Example 1:
Input:
["NumArray", "sumRange", "sumRange", "sumRange"]
[[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
Output:
[null, 1, -1, -3]

Example
Input:
["NumArray", "sumRange", "sumRange"]
[[[5, 6, 7, 8, 9]], [1, 3], [0, 4]]
Output:
[null, 21, 35]

Constraints:

1 <= nums.length <= 10^4

-10^5 <= nums[i] <= 10^5

0 <= left <= right < nums.length

At most 10^4 calls to sumRange
"""

# class numArray:
#     def __init__(self, nums):
#         self.nums = nums

#     def sumRange(self, left, right):
#         pass


nums = [1, 1, 1, 1, 1, 1]
nums = numArray(nums)

"""left,
Example 1:
Input:
nums = [-2, 0, 3, -5, 2, -1]
Range = [0, 2]
output: 1

Example 2: 
Input: 
nums = [-2, 0, 3, -5, 2, -1]
Range = [2, 5]
output: -1 

Range = [2, 5, 4]
"""

def sum_range(nums, Range):
    left = Range[0]
    right = Range[-1]

    total_sum = 0
    
    for i in range(left, right + 1):
        total_sum += nums[i]
    
    return total_sum
        
    # return sum(nums[Range[0] : Range[-1] + 1])

"""
Example 1:
Input:
nums = [-2, 0, 3, -5, 2, -1]
Range = [0, 2]
output: -4

Example 2: 
Input: 
nums = [-2, 0, 3, -5, 2, -1]
Range = [2, 4]
output: -3

"""

def out_of_range(nums, Range):
    left, right = Range
    total = 0
    
    if left > 0:
        for i in range(0, left):
            total += nums[i]
    
    if right < len(nums):
        for i in range(right + 1, len(nums)):
            total += nums[i]
            
    return total


class LisBeth:
    def __init__(self, nums):
        self.nums = nums 

    def running_sum(self, left = 0, right = len(nums)):
        total_sum = 0
        for i in range(left, right + 1):
            total_sum += self.nums[i]

        return total_sum

    def sum_range(self, Range):
        left, right = Range
        total_sum = self.running_sum(left, right)
        return total_sum
    
    def out_of_range(self, Range):
        left, right = Range
        total_left = self.running_sum(0, left)
        total_right = self.running_sum(right + 1, len(nums))
        return total_left + total_right    