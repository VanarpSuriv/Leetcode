class Solution(object):
    def xorOperation(self, n, start):
       nums=[]
       for i in range(0,n):
           x=start + 2 * i
           nums.append(x)
       z=nums[0]
       for j in range(1,len(nums)):
           z^=nums[j]
       return z 
print(Solution().xorOperation(5,0))
       