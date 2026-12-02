class Solution(object):
    def firstPalindrome(self, words):
        z=[]
        for i in range(0,len(words)):
            if(words[i]=="".join(reversed(words[i]))):
                z.append(words[i])
                return str(words[i])
        else:
            return ""
