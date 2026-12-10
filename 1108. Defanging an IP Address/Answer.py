class Solution(object):
    def defangIPaddr(self, address):
        z=[]
        for ch in address:
            if (ch=="."):
                z.append("[.]")
            else:
                z.append(ch)
        x="".join(z)
        return x
print(Solution().defangIPaddr("1.1.1.1"))