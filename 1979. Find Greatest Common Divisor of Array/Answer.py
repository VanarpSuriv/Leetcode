class Solution(object):
    def findGCD(self,nums):
        x=max(nums)
        y=min(nums)
        z=[1]
        for i in range(1,x+1):
            if(x%i==0 and y%i==0):
                z.append(i)
        return max(z)