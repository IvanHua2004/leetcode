class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        if k == 0 or n >= k + maxPts - 1:
            return 1.0

        P = [0.0] * (n + 1)
        P[0] = 1.0
        window = 1.0
        answer = 0.0

        for i in range(1, n + 1):
            P[i] = window / maxPts

            if i < k:
                window += P[i]     
            else:
                answer += P[i]      

            if i >= maxPts:
                window -= P[i - maxPts]  

        return answer