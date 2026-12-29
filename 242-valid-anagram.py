# 242. Valid Anagram (Easy)
# Idea: dono shabdon ke akshar gin lo, ginati barabar toh anagram.
from collections import Counter
class Solution:
    def isAnagram(self, s, t):
        return Counter(s) == Counter(t)
