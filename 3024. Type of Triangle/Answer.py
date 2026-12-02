class Solution(object):
    def triangleType(self, nums):
        i=0
        if(nums[i]==nums[i+1]==nums[i+2]):
            return "equilateral"
        elif((nums[i]==nums[i+1] or nums[i+1]==nums[i+2] or nums[i]==nums[i+2]) and (nums[0]+nums[1]>nums[2] and nums[0]+nums[2]>nums[1] and nums[1]+nums[2]>nums[0])):
            return "isosceles"
        elif(nums[0]+nums[1]>nums[2] and nums[0]+nums[2]>nums[1] and nums[1]+nums[2]>nums[0]):
            return "scalene"
        else:
            return "none"
print(Solution().triangleType([8,4,4]))