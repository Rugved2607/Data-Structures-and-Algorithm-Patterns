"""
==========================================
6. Longest Repeating Character Replacement (Medium)
==========================================
Problem: You are given a string s and an integer k. You can change any character 
to any other character at most k times. Return the length of the longest 
substring containing the same letter.

Test Case:
s = "AABABBA", k = 1
Expected Output: 4
"""

def characterReplacement(s, k):
        freq = {}
        left = 0
        result = 0
        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            max_freq = max(freq.values())
            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
        return result

s = "ABAB"
k = 2
print(characterReplacement(s,k))