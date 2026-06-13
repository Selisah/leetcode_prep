"""
## 1. Remove Element (Easy)

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` **in-place**.

You should modify the array so that the first `k` elements contain all elements that are **not equal** to `val`. The order of the remaining elements does not matter.

Return `k`, the number of elements not equal to `val`.

### Example

```python
nums = [3, 2, 2, 3] loop
val = 3
```

Output:

```python
2
```

Because after removing `3`s, the first two positions contain:

```python
[2, 2]
```

function
pointer
loop through array
if num != val: nums[pointer] = num
pointer += 1
return pointer
"""

def remove(nums, val):
    pointer = 0
    loop = 0
    
    # while loop < len(nums):
    #     if nums[loop] != val:
    #         nums[pointer] = num[loop]
    #         pointer += 1
        
    #     loop += 1
    
    for num in nums:
        if num != val:
            nums[pointer] = num
            pointer += 1
            
    return pointer

            
    
    

"""

## 2. Move Zeroes (Easy)

Given an integer array `nums`, move all `0`s to the end of the array while maintaining the relative order of the non-zero elements.

You must perform the operation **in-place** without making a copy of the array.

### Example

```python
nums = [1, 1, 2, 3, 12] read
nums = [1, 0, 2, 3, 12] write

```

After modification:

```python
[1, 3, 12, 0, 0, 5]  read
[1, 3, 12, 0, 0, 5] write
```

"""
def move_zeroes(nums):
    write = 0
    
    for num in nums:
        if num != 0:
            nums[write] = num
            write += 1
            
    while write < len(nums):
        nums[write] = 0
        write += 1
        
    return nums

nums = [0, 1, 0, 3, 12]
def moveZeroes(nums):
    read = 0
    write = 0

    while write <= read and read < len(nums):
        w = nums[write]
        r = nums[read]

        if w == 0 and r != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
        elif w != 0 and r != 0:
            write += 1
        
        read += 1
            
    return nums

print(moveZeroes(nums))



            
            



"""

## 3. Remove Duplicates from Sorted Array (Easy)

Given a **sorted** integer array `nums`, remove the duplicates **in-place** such that each unique element appears only once.

The relative order of the unique elements must be preserved.

Return `k`, the number of unique elements.

After your function returns, the first `k` positions of `nums` should contain the unique values.

### Example

```python
nums = [1, 1, 2]
```

Output:

```python
2
```

Because the first two positions become:

```python
[1, 2]
```

### Another Example

```python
nums = [0,0,1,1,1,2,2,3,3,4]
```

Output:

```python
5
```

Because the first five positions become:

```python
[0,1,2,3,4]
"""