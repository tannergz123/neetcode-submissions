class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashs = {}
        hasht = {}
        if len(s) != len(t):
            return False
        for cs, ct in zip(s,t):
            if cs not in hashs:
                hashs[cs] = 1
            else:
                hashs[cs] += 1
            if ct not in hasht:
                hasht[ct] = 1
            else:
                hasht[ct] += 1
        return hashs == hasht