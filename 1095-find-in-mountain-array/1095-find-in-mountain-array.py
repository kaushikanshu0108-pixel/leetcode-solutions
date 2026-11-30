class Solution:
    def findInMountainArray(self, target: int, mountainArr) -> int:
        n = mountainArr.length()

        left = 0
        right = n - 1

        # Find peak
        while left < right:
            mid = (left + right) // 2

            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                left = mid + 1
            else:
                right = mid

        peak = left

        # Search increasing side
        left = 0
        right = peak

        while left <= right:
            mid = (left + right) // 2
            value = mountainArr.get(mid)

            if value == target:
                return mid
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        # Search decreasing side
        left = peak + 1
        right = n - 1

        while left <= right:
            mid = (left + right) // 2
            value = mountainArr.get(mid)

            if value == target:
                return mid
            elif value > target:
                left = mid + 1
            else:
                right = mid - 1

        return -1