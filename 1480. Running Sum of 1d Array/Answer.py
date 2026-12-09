class Solution(object):
    def runningSum(self, nums):
        z=[]
        k=[]
        y=0
        for i in range(0,len(nums)):
            k.append(nums[i])
            y+=(k[i])
            z.append(y)
        return z
print(Solution().runningSum([1,1,1,1,1]))