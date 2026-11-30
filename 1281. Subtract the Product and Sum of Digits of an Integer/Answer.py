import math         
class Solution(object):
    def subtractProductAndSum(self, n):
        x=[]
        while(n>0):
            x.append(n%10)
            n//=10
        z=sum(x)
        y=math.prod(x)
        return y-z
