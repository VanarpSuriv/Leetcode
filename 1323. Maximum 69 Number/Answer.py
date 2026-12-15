class Solution(object):
    def maximum69Number (self, num):
        x=str(num).replace('6','9',1)
        return int(x)
print(Solution().maximum69Number('9999'))