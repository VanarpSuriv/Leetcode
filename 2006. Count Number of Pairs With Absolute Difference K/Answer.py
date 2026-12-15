class Solution(object):
    def countKDifference(self, nums, k):
        sum=0
        for i in range(0,len(nums)):
            for j in range(1,len(nums)):
                if(abs(nums[i]-nums[j])==k and i<j):
                    sum+=1
        return sum
print(Solution().countKDifference([1,2,2,1],1))