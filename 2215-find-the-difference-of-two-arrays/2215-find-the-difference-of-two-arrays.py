class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set()
        set2 = set()
        total = []
        first = []
        second = []


        for i in nums1:
            set1.add(i)
        
        for i in nums2:
            set2.add(i)
        
        for num in set1:
            if num not in set2:
                first.append(num)

        for num in set2:
            if num not in set1:
                second.append(num)
        
        total.append(first)
        total.append(second)
        return total