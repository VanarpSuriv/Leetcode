class Solution(object):
    def sumOfMultiples(self, n):
        z=[]
        for i in range(1,n+1):
            if(i%3==0 or i%5==0 or i%7==0):
                z.append(i)
        return sum(z)
print(Solution().sumOfMultiples(7))
            