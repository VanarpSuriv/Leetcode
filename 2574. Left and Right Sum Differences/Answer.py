class Solution(object):
    def leftRightDifference(self, nums):
        x=[0]
        z=[]
        y=[]
        k=[]
        if(len(nums)==1):
            return x
        else:
            for i in range(len(nums)-1):
                z.append(nums[i])
                x.append(sum(z))
            z.clear()
            nums.reverse()   
            for j in range(0,len(nums)-1):
                z.append(nums[j])
                y.append(sum(z))
            y.reverse()
            y.append(0)    
        for l in range(0,len(x)):
            k.append(abs(x[l]-y[l]))
        return k
print(Solution().leftRightDifference([10,4,8,3]))
            