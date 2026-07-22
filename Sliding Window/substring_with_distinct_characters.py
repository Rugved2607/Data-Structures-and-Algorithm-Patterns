"""
==========================================
3. Substrings of Size Three with Distinct Characters (Easy)
==========================================
Problem: Given a string s, return the number of "good" substrings of length 3.
A string is good if there are no repeated characters.

Test Case:
s = "xyzzaz", k = 3
Expected Output: 1
Explanation: The only good substring of size 3 is "xyz".
"""

def distinct_characters(s:str,k:int):
    left = 0
    count = 0
    for right in range(len(s)):
        if (right-left+1) == k:
            current = s[left:right+1]
            if len(set(current)) == k:
                count += 1
            left += 1
    return count

s = "abcabcadssss"
print(distinct_characters(s,3))