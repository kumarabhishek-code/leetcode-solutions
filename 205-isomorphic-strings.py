# 205. Isomorphic Strings (Easy)
class Solution:
    def isIsomorphic(self, s, t):
        return len(set(s))==len(set(t))==len(set(zip(s,t)))
