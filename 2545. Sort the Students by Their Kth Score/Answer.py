from operator import itemgetter
class Solution(object):
    def sortTheStudents(self, score, k):
        return sorted(score, key=itemgetter(k), reverse=True)
print(Solution().sortTheStudents([[10,6,9,1],[7,5,11,2],[4,8,3,15]],2))