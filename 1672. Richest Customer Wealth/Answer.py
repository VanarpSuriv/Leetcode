class Solution(object):
    def maximumWealth(self, accounts):
        y=[]
        for i in range(len(accounts)):
            z=accounts[i]
            y.append(sum(z))
        return max(y)
