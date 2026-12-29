class Solution(object):
    def searchRange(self, nums, target):
        start = 0
        end = len(nums)-1
        ans = -1

        while start <= end:
            mid = (start+end)//2

            if target == nums[mid]:
                ans = mid
                end = mid-1
            elif target > nums[mid]:
                start = mid+1
            else:
                end = mid-1

        first = ans

        start = 0
        end = len(nums)-1
        ans = -1

        while start <= end:
            mid = (start+end)//2

            if target == nums[mid]:
                ans = mid
                start = mid+1
            elif target > nums[mid]:
                start = mid+1
            else:
                end = mid-1

        last = ans

        return [first, last]