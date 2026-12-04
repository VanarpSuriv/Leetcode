class Solution(object):
    def rob(self, nums):
        prev2 = 0
        prev1 = 0

        for x in nums:
            best = max(prev1, prev2 + x)
            prev2 = prev1
            prev1 = best

        return best
print(Solution().rob([1,3,1,3,100]))