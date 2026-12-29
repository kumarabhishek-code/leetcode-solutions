# LeetCode 14. Longest Common Prefix (Easy)
# Find the longest common starting part of all words.
class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
