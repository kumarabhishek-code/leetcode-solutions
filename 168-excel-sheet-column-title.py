# 168. Excel Sheet Column Title (Easy)
# Idea: 26 se baar-baar bhaag, akshar banao.
class Solution:
    def convertToTitle(self, columnNumber):
        ans = ""
        while columnNumber:
            columnNumber -= 1
            ans = chr(65 + columnNumber % 26) + ans
            columnNumber //= 26
        return ans
