class Solution(object):
    def maxArea(self, height):
        x=sorted(set(height),reverse=True)
        while(len(x)>1):
            if(x[0]!=x[1]):
                return(x[1]*x[1])
            else: 
                return(x[0]*x[0])
        else:
            return x[0]
print(Solution().maxArea([1,8,6,2,5,4,8,3,7]))