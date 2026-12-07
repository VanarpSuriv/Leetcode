class Solution(object):
    def maxSpending(self, values):
        k=[]
        q=[]
        for i in range (len(values)): 
            for j in range (len(values[i])):
                k.append(values[i][j])
        k.sort()
        for l in range(1,len(k)+1):
            q.append(((k[l-1])*l))
        return sum(q)
print(Solution().maxSpending([[10,8,6,4,2],[9,7,5,3,2]]))