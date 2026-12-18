from collections import Counter
class Solution(object):
  def uniqueOccurrences(self, arr):
    counts = Counter(arr).values()
    return len(counts) == len(set(counts))
