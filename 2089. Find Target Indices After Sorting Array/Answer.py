class Solution(object):
    def targetIndices(self, nums, target):
        nums.sort()
        z=[]
        for i in range(len(nums)):
            if(nums[i]==target):
                z.append(i)
        return z