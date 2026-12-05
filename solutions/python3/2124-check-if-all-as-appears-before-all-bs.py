# 2124. Check if All A's Appears Before All B's (Easy)
# https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/

class Solution:
    def checkString(self, s: str) -> bool:
        seen_b = False
        for c in s:
            if c == 'b':
                seen_b = True
            elif seen_b:  # an 'a' after a 'b'
                return False
        return True
