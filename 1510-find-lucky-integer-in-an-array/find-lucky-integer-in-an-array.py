class Solution(object):
    def findLucky(self, arr):
        c = []

        for i in arr:
            if arr.count(i) == i:
                c.append(i)

        if c:
            return max(c)
        else:
            return -1