from collections import Counter


class Solution(object):
    def findSmallestInteger(self, nums, value):
        count = Counter((num % value + value) % value for num in nums)

        mex = 0
        while True:
            r = mex % value
            if count[r] > 0:
                count[r] -= 1
                mex += 1
            else:
                return mex
