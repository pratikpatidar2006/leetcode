class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
       arr=[] 
       for i in nums1:
           x=nums2.index(i)
           for j in range(x+1,len(nums2)):
               if nums2[j]>i:
                     x=nums2[j]
                     arr.append(x)
                     break
           else:
               arr.append(-1) 
       return arr                

        