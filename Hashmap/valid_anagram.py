"""
==========================================
2. Valid Anagram (Easy)
==========================================
Problem: Given two strings s and t, return True if t is an anagram of s, 
and False otherwise.

Test Case:
s = "anagram", t = "nagaram"
Expected Output: True
"""
def valid_anagram(s:str,t:str)->bool:
    if len(s) != len(t):
        return False
    counts = {}
    for i in s:
        counts[i] = counts.get(i, 0) + 1
    for i in t:
        counts[i] = counts.get(i, 0) - 1

    for count in counts.values():
        if count != 0:
            return False
    return True

print(valid_anagram("anagram", "nagaram"))