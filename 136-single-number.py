# 136. Single Number (Easy)
# Idea: XOR me same number do baar aane se kat jata hai, akela bachta hai.
class Solution:
    def singleNumber(self, nums):
        ans = 0
        for n in nums:
            ans ^= n
        return ans
