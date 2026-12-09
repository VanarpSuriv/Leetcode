class Solution(object):
    def findKthLargest(self, nums, k):
        nums.sort(reverse=True)
        return nums[k-1]
print(Solution().findKthLargest([3,2,3,1,2,4,5,5,6],4))