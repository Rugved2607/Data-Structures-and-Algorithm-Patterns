"""
==========================================
3. Find First and Last Position of Element (Medium)
==========================================
Problem: Given an array of integers sorted in non-decreasing order, 
find the starting and ending position of a given target value.
Must run in O(log N) time.

Test Case:
nums = [5, 7, 7, 8, 8, 10], target = 8
Expected Output: [3, 4]
"""
def search_range(nums: list[int], target: int) -> list[int]:
    
    def get_left_boundary(nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        bound = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                bound = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return bound
        
    def get_right_boundary(nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        bound = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                bound = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return bound

    return [get_left_boundary(nums, target), get_right_boundary(nums, target)]

print(search_range([5, 7, 7, 8, 8, 10], 8))