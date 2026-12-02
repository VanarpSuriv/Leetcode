class Solution(object):
    def mostWordsFound(self, sentences):  
        z=[]      
        l=len(sentences)
        for i in range(0,l):
            z.append(sentences[i].count(' '))
        return max(z)+1
print(Solution().mostWordsFound(["alice and bob love leetcode", "i think so too", "this is great thanks very much"]))