class Solution(object):
    def minChanges(self, s):
        sum=0
        for i in range(0,len(s),2):
            if(s[i]==s[i+1]):
                continue
            else:
                sum+=1
        return sum
print(Solution().minChanges("10"))