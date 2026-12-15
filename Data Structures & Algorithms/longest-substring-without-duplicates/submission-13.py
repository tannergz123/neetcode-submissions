class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        temp = 0
        seen = {}
        for r, c in enumerate(s):
            if c not in seen:
                seen[c] = r
            elif seen[c] >= l:
                l = seen[c] + 1
            seen[c] = r
            longest = max(r - l + 1, longest)
        return longest

"zxyyxyz"