# 125. Valid Palindrome (Easy)
# Idea: sirf letters/numbers rakho, chhota karo, ulta karke compare karo.
class Solution:
    def isPalindrome(self, s):
        text = "".join(ch.lower() for ch in s if ch.isalnum())
        return text == text[::-1]
