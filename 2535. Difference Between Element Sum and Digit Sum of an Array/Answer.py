class Solution(object):
    def differenceOfSum(self, nums):
        dsum=[]
        esum=sum(nums)
        for i in range(len(nums)):
            while(nums[i]>0):
                dsum.append(nums[i]%10)
                nums[i]=nums[i]//10
            dsum.append(nums[i])             
        return abs(sum(dsum)-esum)
print(Solution().differenceOfSum([1,15,6,3]))   