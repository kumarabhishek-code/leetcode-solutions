# 383. Ransom Note (Easy)
# Idea: magazine ke akshar gin lo, ransomNote ke akshar usme hone chahiye.
from collections import Counter
class Solution:
    def canConstruct(self, ransomNote, magazine):
        have = Counter(magazine)
        for ch in ransomNote:
            if have[ch] == 0:
                return False
            have[ch] -= 1
        return True
