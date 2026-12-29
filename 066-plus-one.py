# LeetCode 66. Plus One (Easy)
# Add 1 to a number stored as list of digits. [1,2,9] -> [1,3,0]
class Solution:
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
