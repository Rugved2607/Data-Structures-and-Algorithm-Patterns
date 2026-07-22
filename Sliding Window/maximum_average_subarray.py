"""
==========================================
1. Maximum Average Subarray I (Easy)
==========================================
Problem: Given an array consisting of n integers, find the contiguous subarray 
of given length k that has the maximum average value. Return the maximum average value.

Test Case:
arr = [1, 12, -5, -6, 50, 3], k = 4
Expected Output: 12.75
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
"""


def max_avg_subarray(arr:list[int],k:int):
    size = len(arr)
    if not arr or size<k:
        return 0
    max_avg = float('-inf')
    window_sum = 0
    left = 0
    for right in range(size):
        window_sum = (window_sum+arr[right])

        if (right-left+1)==k:
            window_avg = window_sum/k
            max_avg = max(max_avg,window_avg)
            window_sum -= arr[left]
            left+=1
    
    return max_avg

arr = [1,2,3,4,5,6]
k = 2
ans = max_avg_subarray(arr,k)
print(ans)