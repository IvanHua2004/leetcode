class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        maximum = 0
        currentTotal = 0
        for i in range(k):
            currentTotal += nums[i]
        
        maximum = currentTotal
        left = 0
        right = k-1

        for i in range(len(nums)-k):
            right += 1
            currentTotal -= nums[left]
            currentTotal += nums[right]
            left += 1
            if currentTotal > maximum:
                maximum = currentTotal
        return maximum / k
            