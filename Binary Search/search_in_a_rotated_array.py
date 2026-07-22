"""
==========================================
4. Search in a Rotated Sorted Array (Medium)
==========================================
Problem: Given a rotated sorted array and a target, return the index 
of the target. Must run in O(log N) time.

Test Case:
nums = [4, 5, 6, 7, 0, 1, 2], target = 0
Expected Output: 4
"""
def search_rotate(nums:list[int],target:int):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1

print(search_rotate([4, 5, 6, 7, 0, 1, 2],0))