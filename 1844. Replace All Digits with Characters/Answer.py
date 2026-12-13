class Solution(object):
    def replaceDigits(self, s):
        z=[]
        x=0
        for ch in s: 
            if(ch.isdigit()==False):
                z.append(ch)
            else:
                x=(int(ch)+ord(z[len(z)-1]))
                z.append(chr(x))
        return "".join(z)
