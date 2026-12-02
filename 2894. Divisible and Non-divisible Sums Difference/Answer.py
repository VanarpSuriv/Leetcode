class Solution(object):
    def differenceOfSums(self, n, m):
        z=[]
        y=[]
        for i in range(n+1):
            if(i%m==0):
                y.append(i)
            elif(i%m!=0):
                z.append(i)
            else:
                return 0
        k=sum(z)-sum(y)
        return k
print(Solution().differenceOfSums(10,3))