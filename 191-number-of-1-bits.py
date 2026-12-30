# 191. Number of 1 Bits (Easy)
# Idea: binary me 1 gin lo.
class Solution:
    def hammingWeight(self, n):
        return bin(n).count("1")
