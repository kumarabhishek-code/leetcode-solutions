# LeetCode 9. Palindrome Number (Easy)
# Problem: Check if a number reads the same forward and backward.
# Example: 121 -> True, 123 -> False, -121 -> False
# Approach: Negative numbers are not palindromes. Convert the number
# to text and compare it with its reverse text[::-1].

class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False
        text = str(x)
        return text == text[::-1]
