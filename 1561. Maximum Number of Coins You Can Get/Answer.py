class Solution(object):
    def maxCoins(self, piles):
        z=[]
        piles.sort(reverse=True)
        
        for i in range(1,2*(len(piles)//3),2):
            z.append(piles[i])
        return(sum(z))
print(Solution().maxCoins([9,8,7,6,5,1,2,3,4]))