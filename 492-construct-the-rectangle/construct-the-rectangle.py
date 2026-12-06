class Solution(object):
    def constructRectangle(self, area):
        arr=int(area**0.5)
        l=0 
        w=0
        while arr<=area:
              if area%arr==0:
                     l=area/arr
                     w=arr
                     arr=l
                     if l>=w:
                         return [l,w]
                         break       
              else:
                  arr+=1

        