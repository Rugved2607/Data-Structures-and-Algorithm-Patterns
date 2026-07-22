"""
==========================================
1. Standard Binary Search (Easy)
==========================================
Problem: Given a sorted array of integers and a target, return the index 
of the target. If it does not exist, return -1. Must be O(log N).

Test Case:
nums = [1, 2, 3, 4, 5, 6], target = 5
Expected Output: 4
"""

def binary_search(nums:list[int], target:int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right ) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        elif nums[mid] > target:
            right = mid - 1
    
    return -1

print(binary_search([1,2,3,4,5,6],5))