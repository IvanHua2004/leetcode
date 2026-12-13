class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dictionary = {}
        set1 = set()

        for num in arr:
            if num not in dictionary:
                dictionary[num] = 1
            else:
                dictionary[num] += 1
            
        for key, value in dictionary.items():
            if value in set1:
                return False
            set1.add(value)
        return True