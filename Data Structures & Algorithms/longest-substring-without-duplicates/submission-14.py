class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        l = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
                
            seen.add(s[right])
            le = right - left + 1
            if l < le:
                l = le
        return l
