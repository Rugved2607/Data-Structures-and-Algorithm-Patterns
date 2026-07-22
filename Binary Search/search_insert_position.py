"""
==========================================
2. Search Insert Position (Easy)
==========================================
Problem: Given a sorted array of distinct integers and a target value, 
return the index if the target is found. If it is not found, return 
the index where it would be if it were inserted in order.
Must run in O(log N) runtime complexity.

Test Case 1 (Target exists):
nums = [1, 3, 5, 6], target = 5
Expected Output: 2

Test Case 2 (Target missing, insert at end):
nums = [1, 3, 5, 7], target = 8
Expected Output: 4
"""
def search_insert_position(nums: list[int],target: int):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right ) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        elif nums[mid] > target:
            right = mid - 1
    
    return left

print(search_insert_position([1,3,5,7],8))