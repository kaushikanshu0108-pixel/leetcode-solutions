class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bound(isUpper):
            left = 0
            right = len(nums)

            while left < right:
                mid = (left + right) // 2

                if nums[mid] < target or (isUpper and nums[mid] == target):
                    left = mid + 1
                else:
                    right = mid

            return left

        start = bound(False)
        end = bound(True) - 1

        if start <= end and start < len(nums) and nums[start] == target:
            return [start, end]

        return [-1, -1]