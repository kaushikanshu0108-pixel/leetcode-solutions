class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        from collections import Counter

        a = Counter(ransomNote)
        b = Counter(magazine)

        return all(b[ch] >= count for ch, count in a.items())