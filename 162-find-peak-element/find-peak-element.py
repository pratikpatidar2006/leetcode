class Solution(object):
    def findPeakElement(self, nums):
       if len(nums)==1:
            return 0
       elif nums[0]>nums[1]:
              return 0 
       elif nums[len(nums)-1]>nums[len(nums)-2]:
             return len(nums)-1 
       else:
          s=1
          e=len(nums)-2
          while s<=e:
              mid=(s+e)/2                 
              if nums[mid]>nums[mid+1] and nums[mid]>nums[mid-1]:
                   return mid
              elif nums[mid]<nums[mid+1] :
                    s=mid+1
              else:
                   e=mid-1          