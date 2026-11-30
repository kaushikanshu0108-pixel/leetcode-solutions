class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        seen = set()
        left = 0
        curr = 0
        best = 0

        for right, num in enumerate(nums):
            while num in seen:
                seen.remove(nums[left])
                curr -= nums[left]
                left += 1

            seen.add(num)
            curr += num
            best = max(best, curr)

        return best