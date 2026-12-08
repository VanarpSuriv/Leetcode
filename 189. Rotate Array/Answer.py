class Solution(object):
    def rotate(self, nums, k):
            x=len(nums)
            z=[]
            if(k<len(nums)):
                for i in range(1,k+1):
                    z.append(nums[x-i])
                    nums.pop()
                z.reverse()
                y=(z+nums)
                return y
        
print(Solution().rotate([1,2],1))
            