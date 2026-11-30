class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        nums = set(nums)
        i = 1

        while i in nums:
            i += 1

        return i