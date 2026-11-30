class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()

        left = 1
        right = position[-1] - position[0]
        answer = 0

        def canPlace(distance):
            count = 1
            last = position[0]

            for p in position[1:]:
                if p - last >= distance:
                    count += 1
                    last = p

            return count >= m

        while left <= right:
            mid = (left + right) // 2

            if canPlace(mid):
                answer = mid
                left = mid + 1
            else:
                right = mid - 1

        return answer