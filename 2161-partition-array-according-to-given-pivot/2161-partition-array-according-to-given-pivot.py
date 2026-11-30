class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        left = [x for x in nums if x < pivot]
        middle = [x for x in nums if x == pivot]
        right = [x for x in nums if x > pivot]

        return left + middle + right