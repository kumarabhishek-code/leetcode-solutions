# LeetCode 58. Length of Last Word (Easy)
class Solution:
    def lengthOfLastWord(self, s):
        words = s.strip().split()
        return len(words[-1])
