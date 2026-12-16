class Solution(object):
    def minimumCost(self, cost):
        cost.sort(reverse=True)
        z=[]
        for k in range(0,len(cost)):
            if(k%3!=2):
                z.append(cost[k])
        return sum(z)
            