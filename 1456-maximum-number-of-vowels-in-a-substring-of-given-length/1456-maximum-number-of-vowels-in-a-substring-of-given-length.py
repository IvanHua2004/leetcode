class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        currentTotal = 0
        maximum = currentTotal 

        for char in s[0:k]:
            if char in vowels:
                currentTotal += 1
        
        maximum = currentTotal 

        left = 0
        right = k-1
        for i in range(len(s)-k):
            right += 1
            if s[left] in vowels:
                currentTotal -= 1
            if s[right] in vowels:
                currentTotal += 1
            if currentTotal > maximum:
                maximum = currentTotal
            
            left += 1
        return maximum
            






        