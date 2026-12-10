class Solution(object):
    def minPairSum(self, nums):
        x=sorted(nums)
        y=sorted(nums,reverse=True)
        z=[]
        for i in range(0,len(nums)):
            z.append(((x[i])+(y[i])))
        return max(z)
print(Solution().minPairSum([3,5,4,2,4,6]))
            