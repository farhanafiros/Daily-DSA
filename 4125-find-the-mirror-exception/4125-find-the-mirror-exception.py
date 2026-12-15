class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            reverse = int(str(i)[::-1])
            if reverse not in nums:
                return i
        return -1 