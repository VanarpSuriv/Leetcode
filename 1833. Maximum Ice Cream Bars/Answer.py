class Solution(object):
    def maxIceCream(self, costs, coins):
        costs.sort()
        total=0
        s=0
        for i in costs:
            total+=i
            if(total<=coins):
                s+=1
        return s 
            