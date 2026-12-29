# 169. Majority Element (Easy)
# Idea: Counter se gin lo, sabse zyada baar aane wala jawab hai.
from collections import Counter
class Solution:
    def majorityElement(self, nums):
        return Counter(nums).most_common(1)[0][0]
