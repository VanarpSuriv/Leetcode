class Solution(object):
    def countPairs(self, nums, target):
        nums.sort()
        sum=0
        for i in range(0,len(nums)-1):
            for j in range(len(nums)):
                if((nums[i]+nums[j])<target and j>i):
                    sum+=1
        return sum
print(Solution().countPairs([-6,2,5,-2,-7,-1,3],-2))