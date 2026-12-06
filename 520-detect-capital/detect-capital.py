class Solution(object):
    def detectCapitalUse(self, word):
        x=0
        if word[0]<="Z" and word[0]>="A":
                x=1
        small=0
        big=0        
        for i in range(x,len(word)):
               if word[i]<="Z" and word[i]>="A":
                       big+=1
               else:
                      small+=1
        if small>0 and big>0:
               return False
        else:
              return True                             

              

                        