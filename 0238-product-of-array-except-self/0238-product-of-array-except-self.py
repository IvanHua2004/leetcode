class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        arr = [1]*len(nums)
        left = 1
        right = 1
        n = len(nums)
        for i in range(n):
            arr[i] *= left
            left *= nums[i]
        
        for i in range(n-1, -1, -1):
            arr[i] *= right
            right *= nums[i]

        return arr

