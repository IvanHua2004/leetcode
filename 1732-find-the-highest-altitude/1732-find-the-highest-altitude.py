class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        current = 0
        maximum = 0
        for i in gain:
            current += i
            maximum = max(maximum, current)
        
        return maximum