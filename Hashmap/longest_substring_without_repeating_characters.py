"""
==========================================
3. Longest Substring Without Repeating Characters (Medium)
==========================================
Problem: Given a string s, find the length of the longest contiguous 
substring without repeating characters.

Test Case:
s = "abcabcbb"
Expected Output: 3 (The substring is "abc")
"""
def longest_substring(s:str):
    left = 0
    max_length = 0
    seen = {}
    for right,char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_length = max(max_length,right-left+1)
    return max_length

print(longest_substring("abcabcbb"))