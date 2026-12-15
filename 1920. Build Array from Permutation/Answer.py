class Solution(object):
    def buildArray(self, nums):
        z=[]
        for i in range(len(nums)):
            z.append((nums[nums[i]]))
        return z
