class Solution(object):
    def isPowerOfTwo(self, n):
         while n:
             if n==1:
                 return True
             elif n%2==0:
                  n=n/2
             else:
                 return False 
         return False                  