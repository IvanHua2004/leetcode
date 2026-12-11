class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums = sorted(nums)
        left = 0
        right = len(nums) - 1
        op = 0

        while left < right:
            pair = nums[left] + nums[right]
            if pair == k:
                op += 1
                left += 1
                right -= 1
            elif pair > k:
                right -= 1
            else:
                left += 1
        return op