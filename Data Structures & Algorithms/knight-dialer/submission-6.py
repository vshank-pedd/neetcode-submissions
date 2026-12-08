from functools import cache
import sys
sys.setrecursionlimit(10000)
class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7
        jumps = {0:(4,6), 1:(6,8), 2:(7,9), 3:(4,8), 4:(3,9,0),
         5:(), 6:(1,7,0), 7:(2,6), 8:(1,3), 9:(2,4)}
        #n=3
        @cache
        def bfs(num: int, limit:int):
            sum = 0
            arr = jumps.get(num)
            if (limit==1):
                return 1
            for inte in jumps[num]:
                sum = (sum + bfs(inte, limit-1))%MOD
            return sum

            

        total = 0
        for num in range(10):
            total = (total + bfs(num, n)) % MOD
        return total

