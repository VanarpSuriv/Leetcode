class Solution(object):
    def majorityElement(self, nums):
        x=int(len(nums)//2)
        nums.sort()
        return(nums[x])             