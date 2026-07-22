"""
==========================================
2. Squares of a Sorted Array (Easy)
==========================================
Problem: Given an integer array sorted in non-decreasing order, return an 
array of the squares of each number sorted in non-decreasing order.

Test Case:
arr = [-4, -1, 0, 3, 10]
Expected Output: [0, 1, 9, 16, 100]
"""
def squares_sorted(arr: list[int]) -> list[int]:
    n = len(arr)
    result = [0] * n  
    left = 0
    right = n - 1
    
    for i in range(n - 1, -1, -1):
        left_square = arr[left] * arr[left]
        right_square = arr[right] * arr[right]
        if left_square > right_square:
            result[i] = left_square
            left += 1
        else:
            result[i] = right_square
            right -= 1
            
    return result

print(squares_sorted(arr=[-4, -1, 0, 3, 10])) 