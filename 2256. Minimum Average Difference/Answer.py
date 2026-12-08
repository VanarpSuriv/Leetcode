class Solution(object):
    def minimumAverageDifference(self, nums):
        z=0
        l=[]
        y=sum(nums)
        for i in range(len(nums)):
            z+=nums[i]
            if(i==len(nums)-1):
                x=abs(z//(i+1))
            else:
                x=abs(((z//(i+1)))-(((y-z)//(len(nums)-i-1))))
            l.append(x)
        return l.index((min(l)))
print(Solution().minimumAverageDifference([0]))