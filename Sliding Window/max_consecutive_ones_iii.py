"""
==========================================
4. Max Consecutive Ones III (Medium)
==========================================
Problem: Given a binary array nums and an integer k, return the maximum number 
of consecutive 1s in the array if you can flip at most k 0s.

Test Case:
arr = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Expected Output: 6
"""


def consecutive_ones_iii(arr: list[int], k: int) -> int:
    left = 0
    max_length = 0
    zero_count = 0
    
    for right in range(len(arr)):
        if arr[right] == 0:
            zero_count += 1

        while zero_count > k:
            if arr[left] == 0:
                zero_count-=1
            left += 1

        max_length = max(max_length, right - left + 1)
        
    return max_length

arr = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
print(consecutive_ones_iii(arr,k))