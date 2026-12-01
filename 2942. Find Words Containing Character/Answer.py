class Solution(object):
    def findWordsContaining(self, words, x):
       y=[]
       for i in range(len(words)):
        for j in range(len(words[i])):
            if(words[i][j]==x):
                y.append(i) 
                break
       else:
          return y    
