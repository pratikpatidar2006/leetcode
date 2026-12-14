class Solution(object):
    def majorityElement(self, nums):
        final = {}
        limit = len(nums) // 2
        for i in nums:
            final[i] = final.get(i, 0) + 1
            if final[i] > limit:
                return i

                

        