class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        maximum = min(height[left], height[right]) * (len(height)-1)
        while left < right:
            if height[left] < height[right]:
                left += 1
                maximum = max(maximum, min(height[left], height[right]) * (right-left))
            else:
                right -= 1
                maximum = max(maximum, min(height[left], height[right]) * (right-left))
        return maximum
