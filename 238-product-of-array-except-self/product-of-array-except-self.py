class Solution(object):
    def productExceptSelf(self, nums):
       result = []
       left = 1

       # Calculate product of all elements on the left
       for i in range(len(nums)):
          result.append(left)
          left = left * nums[i]

       right = 1

# Multiply by product of all elements on the right
       for i in range(len(nums) - 1, -1, -1):
           result[i] = result[i] * right
           right = right * nums[i]

       return result