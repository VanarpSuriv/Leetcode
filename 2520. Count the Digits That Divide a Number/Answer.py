class Solution(object):
    def countDigits(self, num):
        sum=0
        z=[str(num)]
        for i in range (0,len(z[0])):
            if(num%int(z[0][i])==0):
                sum+=1
                continue 
        return sum
        
print(Solution().countDigits(7))