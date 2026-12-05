class Solution(object):
    def isValid(self, s):
        z = []
        for ch in s:
            if ch == '(':
                z.append(')')
            elif ch == '[':
                z.append(']')
            elif ch == '{':
                z.append('}')
            elif ch == '<':
                z.append('>')
            else:
                if not z or z.pop() != ch:
                    return False
        return len(z) == 0
print(Solution().isValid("("))

