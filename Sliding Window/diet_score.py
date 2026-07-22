"""
==========================================
2. Diet Plan Performance (Easy)
==========================================
Problem: Given an array of calories consumed over n days, k, lower, and upper.
For every sequence of k consecutive days:
- If sum < lower, lose 1 point.
- If sum > upper, gain 1 point.
Return total points.

Test Case:
calories = [1, 2, 3, 4, 5], k = 2, lower = 3, upper = 6
Expected Output: 2
Explanation: Window sums are 3, 5, 7, 9. 
7 > 6 (+1 point), 9 > 6 (+1 point). Total = 2.
"""


def diet_score(calories:list[int],k:int,lower:int, higher:int):
    size = len(calories)
    if not calories or size<k:
        return 0
    window_sum = 0
    left = 0
    score = 0
    for right in range(size):
        window_sum = (window_sum+calories[right])
        print(window_sum)
        if (right-left+1)==k:
            if window_sum>higher:
                score +=1
            elif window_sum < lower :
                score-=1
            window_sum -= calories[left]
            left += 1
    
    return score

calories = [1,2,3,4,5]
k = 2
lower = 3
higher = 6
ans = diet_score(calories,k,lower,higher)
print(ans)