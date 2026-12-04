class Solution(object):
    def firstMatchingIndex(self, s):
        n=len(s)
        for i in range(n):
            if(s[i] == s[n - i - 1]):
                return i
        else:
            return -1
print(Solution().firstMatchingIndex("abcdab"))