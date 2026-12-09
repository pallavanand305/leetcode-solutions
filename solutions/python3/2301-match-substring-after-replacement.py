# 2301. Match Substring After Replacement (Hard)
# https://leetcode.com/problems/match-substring-after-replacement/

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                a, b = sub[j], s[i + j]
                if a != b and b not in allowed.get(a, ()):
                    break
            else:
                return True
        return False
