# LeetCode 1. Two Sum (Easy)
# Problem: Find two numbers in the list that add up to the target,
# and return their positions (indices).
# Example: nums = [2, 7, 11, 15], target = 9 -> [0, 1] because 2 + 7 = 9
# Approach: Check every pair with two loops (i = first number,
# j = numbers after it). If the sum matches the target, return [i, j].

class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
