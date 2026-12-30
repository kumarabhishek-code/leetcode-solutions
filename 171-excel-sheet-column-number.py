# 171. Excel Sheet Column Number (Easy)
# Idea: har akshar ko 26 se guna karke jodo.
class Solution:
    def titleToNumber(self, columnTitle):
        ans = 0
        for ch in columnTitle:
            ans = ans * 26 + (ord(ch) - 64)
        return ans
