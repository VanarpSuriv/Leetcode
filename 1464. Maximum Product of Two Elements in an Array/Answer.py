class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        y=(nums[((len(nums)-2))]-1)*(nums[((len(nums)-1))]-1)
        return y
print(Solution().maxProduct([3,4,5,2])) 