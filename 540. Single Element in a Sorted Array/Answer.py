from collections import Counter
class Solution(object):
    def singleNonDuplicate(self, nums):
        x=Counter(nums)
        for k,v in x.items():
            if v==1:
                return k
             
