class Solution(object):
    def increasingTriplet(self, nums):
        first=max(nums)
        second=max(nums)
        third=max(nums)

        for i in range(len(nums)):
             if first>=nums[i]:
                  first=nums[i]
             elif second>=nums[i]:
                   second=nums[i]
             else:
                   return True
        return False                         
        