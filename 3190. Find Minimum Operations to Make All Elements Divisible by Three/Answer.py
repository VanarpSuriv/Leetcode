class Solution(object):
    def minimumOperations(self, nums):
        sum=0
        for i in nums: 
            if(i%3!=0):
                i=i+1
                if(i%3!=0):
                    i-=2
                sum+=1
        return sum

                
