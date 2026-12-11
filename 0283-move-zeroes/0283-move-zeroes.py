class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeros = 0
        current = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
            else:
                nums[current] = nums[i]
                current += 1
        
        for i in range(len(nums)-1, len(nums)-zeros-1, -1):
            nums[i] = 0
        

        