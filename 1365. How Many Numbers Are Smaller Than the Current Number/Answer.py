class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        sum=0
        z=[]                        
        for i in range(len(nums)):
            for int in nums:
                if(int<nums[i]):
                    sum+=1
            z.append(sum)
            sum=0
        return z
print(Solution().smallerNumbersThanCurrent([8,1,2,2,3]))