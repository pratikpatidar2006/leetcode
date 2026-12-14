class Solution(object):
    def findKthLargest(self, nums, k):
        x=sorted(nums)
        return x[-k]
        

        