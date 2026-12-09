class Solution(object):
    def coloredCells(self, n):
        y=1
        if(n==1):
            return 1
        else:
            for i in range(1,n):
                y+=(4*i)
            return y
