# 283. Move Zeroes (Easy)
# Idea: non-zero aage bharo, baaki jagah zero.
class Solution:
    def moveZeroes(self, nums):
        pos = 0
        for n in nums:
            if n != 0:
                nums[pos] = n
                pos += 1
        while pos < len(nums):
            nums[pos] = 0
            pos += 1
