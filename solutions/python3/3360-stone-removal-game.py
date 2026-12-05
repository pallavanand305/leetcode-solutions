# 3360. Stone Removal Game (Easy)
# https://leetcode.com/problems/stone-removal-game/

class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice_turn = True
        take = 10
        while take > 0 and n >= take:
            n -= take
            take -= 1
            alice_turn = not alice_turn
        # The player whose turn it is can't move and loses
        return not alice_turn
