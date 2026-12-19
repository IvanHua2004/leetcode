from functools import cache
from math import comb
from typing import List

class Solution:
    def getProbability(self, balls: List[int]) -> float:
        n = sum(balls) // 2

        @cache
        def ways(i, count, diff):
            if count > n:
                return 0
            if i == len(balls):
                return 1 if count == n and diff == 0 else 0

            total = 0
            for x in range(balls[i] + 1):
                if x == 0:
                    change = -1
                elif x == balls[i]:
                    change = 1
                else:
                    change = 0
                total += comb(balls[i], x) * ways(i + 1, count + x, diff + change)
            return total

        return ways(0, 0, 0) / comb(2 * n, n)