class Solution(object):
    def getConcatenation(self, nums):
        z=[]
        for i in range(0,len(nums)):
            z.append(nums[i])
        z+=z  
        return z