from collections import Counter
class Solution(object):
    def singleNumber(self, nums):
        x=(Counter(nums)) 
        for k,v in x.items():
            if(v==1):
                return k
print(Solution().singleNumber([4,1,2,1,2]))