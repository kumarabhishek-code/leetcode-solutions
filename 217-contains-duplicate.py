# 217. Contains Duplicate (Easy)
# Idea: set duplicate hata deta hai; size kam hua matlab duplicate tha.
class Solution:
    def containsDuplicate(self, nums):
        return len(set(nums)) != len(nums)
