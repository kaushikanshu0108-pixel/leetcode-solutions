class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2

            needed = 1
            current = 0

            for weight in weights:
                if current + weight > mid:
                    needed += 1
                    current = 0

                current += weight

            if needed <= days:
                right = mid
            else:
                left = mid + 1

        return left