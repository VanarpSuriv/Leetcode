class Solution(object):
    def numOfPairs(self, nums, target):
        sum=0
        for i in range(0,len(nums)):
            for j in range(0,len(nums)):
                if((nums[i]+nums[j])==target and i!=j):
                    sum+=1
        return sum
print(Solution().numOfPairs(["777","7","77","77"],"7777"))