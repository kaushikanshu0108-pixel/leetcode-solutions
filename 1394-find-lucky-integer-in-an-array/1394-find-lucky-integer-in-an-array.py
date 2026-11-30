class Solution:
    def findLucky(self, arr: list[int]) -> int:
        from collections import Counter

        freq = Counter(arr)

        for num in sorted(freq, reverse=True):
            if freq[num] == num:
                return num

        return -1