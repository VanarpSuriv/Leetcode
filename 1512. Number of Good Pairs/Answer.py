class Solution(object):
    def numIdenticalPairs(self, nums):
        sum=0
        for i in range(len(nums)):
            for j in range(1,len(nums)):
                if(nums[i] == nums[j] and i<j):
                    sum+=1
        return sum
