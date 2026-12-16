import math
class Solution(object):
    def minOperations(self, nums, numsDivide):
        nums.sort()
        g = math.gcd(*numsDivide)
        sum = 0
        for num in nums:
            if g % num == 0:
                return sum
            sum += 1
        return -1

