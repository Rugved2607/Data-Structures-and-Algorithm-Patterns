"""
==========================================
1. Valid Palindrome (Easy)
==========================================
Problem: Given a string s, return True if it is a palindrome, considering 
only alphanumeric characters and ignoring cases.

Test Case:
s = "A man, a plan, a canal: Panama"
Expected Output: True
"""

import string
def valid_palindrome(s:str):
    left,right = 0,len(s) - 1
    while left <= right:
        if not s[left].isalnum():
            left+=1
            continue
        elif not s[right].isalnum():
            right-=1
            continue

        if s[left].lower() == s[right].lower():
            left+=1
            right-=1
        else:
            return False
    return True
        
print(valid_palindrome("A man, a plan, a canal: Panama"))