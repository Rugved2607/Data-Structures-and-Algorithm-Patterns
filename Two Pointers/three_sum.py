# ==========================================
# 3. 3Sum (Medium)
# ==========================================
# Problem: Given an integer array nums, return all the triplets 
# [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, 
# and nums[i] + nums[j] + nums[k] == 0. No duplicate triplets allowed.
#
# Test Case:
# nums = [-1, 0, 1, 2, -1, -4]
# Expected Output: [[-1, -1, 2], [-1, 0, 1]]

def three_sum(nums: list[int]):
    nums.sort()  
    result = []
    for i in range(len(nums)):   
        if i > 0 and nums[i] == nums[i-1]:
            continue     
        left = i + 1
        right = len(nums) - 1
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
            elif current_sum < 0:
                left += 1
            else:
                right -= 1
    return result


print(three_sum([-1, 0, 1, 2, -1, -4]))