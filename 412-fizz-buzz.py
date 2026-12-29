# 412. Fizz Buzz (Easy)
# Idea: 15 se kata toh FizzBuzz, 3 se Fizz, 5 se Buzz, warna number.
class Solution:
    def fizzBuzz(self, n):
        ans = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                ans.append("FizzBuzz")
            elif i % 3 == 0:
                ans.append("Fizz")
            elif i % 5 == 0:
                ans.append("Buzz")
            else:
                ans.append(str(i))
        return ans
