class Solution(object):
    def rearrangeArray(self, nums):
        k=[]
        z=[]
        y=[]
        for n in nums:
            if(n>0):
                k.append(n)
            else:
                z.append(n)
        for i in range(0,len(nums)):
                if(i==0):
                    y.append(k[0])
                elif(i%2==0):
                    y.append(k[i//2])
                else:
                    y.append(z[i//2])
        return y
print(Solution().rearrangeArray([3,1,-2,-5,2,-4]))
