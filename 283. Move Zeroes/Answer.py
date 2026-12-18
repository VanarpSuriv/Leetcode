class Solution(object):
    def moveZeroes(self, nums):
        sum = 0
        for num in nums:
            if num != 0:
                nums[sum] = num
                sum += 1
        for i in range(sum, len(nums)):
            nums[i] = 0