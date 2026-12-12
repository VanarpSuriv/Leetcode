class Solution(object):
    def scoreOfString(self, s):
        z=[]
        y=[]
        for ch in s:
            x=ord(ch)
            z.append(x)
        for i in range(0,len(z)-1):
            l=abs(z[i]-z[i+1])
            y.append(l)
        return sum(y)
