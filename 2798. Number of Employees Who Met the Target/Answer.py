class Solution(object):
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        sum=0
        for i in range(0,len(hours)):
            if(hours[i]>=target):
                sum+=1
                continue
        return sum
print(Solution().numberOfEmployeesWhoMetTarget([0,1,2,3,4],5))