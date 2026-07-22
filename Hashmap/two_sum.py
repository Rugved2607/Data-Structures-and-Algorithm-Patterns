"""
==========================================
1. Two Sum (Easy)
==========================================
Problem: Given an array of integers nums and an integer target, return indices 
of the two numbers such that they add up to target.

Test Case:
nums = [2, 7, 23, 12, 30], target = 9
Expected Output: [0, 1]
"""
def two_sum(nums: list[int],target:int):
    seen = {}
    for i,num in enumerate(nums):
        number = target - num
        if number in seen:
            return [seen[number],i]
        else:
            seen[num] = i
    
    return [-1,-1]

nums = [2,7,23,12,30]
print(two_sum(nums,9))