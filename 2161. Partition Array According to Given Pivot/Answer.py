class Solution(object):
    def pivotArray(self, nums, pivot):
        z=[]
        k=[]
        l=[]
        for i in range(len(nums)):
            if(nums[i]<pivot):
                z.append(nums[i])
            elif(nums[i]==pivot):
                l.append(nums[i])
            else:
                k.append(nums[i])
        return z+l+k
print(Solution().pivotArray([9,12,5,10,14,3,10],10))
