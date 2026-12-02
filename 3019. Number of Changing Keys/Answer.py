class Solution(object):
    def countKeyChanges(self, s):
        j=0
        x=(s.lower())
        ascii=[ord(char) for char in x]
        for i in range(len(ascii)-1):
            if(ascii[i+1]==ascii[i]):
                continue
            else:
                j+=1
        return j