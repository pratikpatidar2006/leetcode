class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        high = 0
        curr = 0
        for i in nums:
            if i == 1:
                curr += 1
            else:
                if curr > high:
                    high = curr
                curr = 0     
        return max(high, curr)
