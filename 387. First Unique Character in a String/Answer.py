from collections import Counter
class Solution(object):
    def firstUniqChar(self, s):
       x=Counter(s)
       for c in s:
           if x[c]==1:
               return s.index(c)
       else:
        return -1
