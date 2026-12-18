
class Solution(object):
    def maxAscendingSum(self, nums):
        sum = nums[0]
        prev = nums[0]
        maxx = 0

        for i in range(1, len(nums)):
            if nums[i] > prev:
                sum += nums[i]
                prev = nums[i]
            else:
                maxx = max(maxx, sum)
                sum = nums[i]
                prev = nums[i]

        maxx = max(maxx, sum)

        return maxx
